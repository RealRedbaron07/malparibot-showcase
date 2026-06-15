# MalpariBot — Technical Walkthrough (Software Engineers)

> Conceptual documentation only. Proprietary implementation stays in the private repo.

## System architecture

MalpariBot is a **research/runtime split**:

1. **Offline evaluation** — walk-forward backtests, feature ablation, model compare
2. **Online paper loop** — scan symbols, apply gates, open/close paper positions, log decisions
3. **Parallel alert mode** — ETF watchlist analysis (alert-only, no execution)
4. **Safety shell** — live-readiness, preflight, secret scan, git auto-update

Default mode: **PAPER**. Live: **OFF** and multi-gated.

## Data flow

1. OHLCV fetched (Binance public API / yfinance fallback) → cached locally
2. Features built per symbol/timeframe → model inference (p_up, confidence)
3. Regime analyzer merges technical + BTC macro proxy + news sentiment (if available)
4. Thesis layer classifies horizon (scalp → macro swing) and exit style
5. Risk manager computes size, checks cost/fee/liquidation/symbol-side gates
6. Paper execution simulates fill + SL/TP brackets
7. Closed trades feed rolling gates and optional online retrain (candidate staged → PnL gate → promote or discard)

## Paper trading flow

- `trade_bot` scans configured crypto symbols only (not ETF watchlist)
- Each candidate passes: model threshold → regime adjustment → macro/news → vol regime → risk gates
- Opens at most N concurrent paper positions with adaptive leverage (7x–25x cap)
- Exits: SL/TP, trailing, stagnation, thesis break — **no averaging down**

## Risk manager

Central gatekeeper before any paper open:

- Min expected net profit after fees (tiny-PnL filter)
- Fee-to-profit ratio, min notional rescue (bounded)
- Daily loss/fee breakers, drawdown breaker
- Per-symbol-side rolling PF/expectancy gates
- Liquidation buffer vs stop distance

Rejected trades logged to `rejected_trades.jsonl` (private, gitignored).

## PnL-gated model promotion

- Online retrain may improve val_loss but **does not** overwrite `best_model.pt` immediately
- Candidate staged as `candidate_model.pt`
- Promotion requires holdout + walk-forward PnL-first criteria (PF, expectancy, drawdown, fee drag, fold stability)
- Accuracy/val_loss: **diagnostic only**

## Walk-forward evaluation

- Rolling train/test windows on historical data
- Aggregates execution drag (fees + spread/slippage), not taker fees alone
- Refuses promotion on thin history, single lucky fold, or compounding dependency
- CLI: `python -m trading_bot.walk_forward --smoke`

## Symbol-side gates

- Per (symbol, side) rolling window — blocks chronic losers
- Probe mode after cooldown (reduced size) — not a blanket LONG/SHORT ban

## Macro/news regime analyzer

- Combines multi-TF trend, volume confirmation, BTC proxy, optional news score
- Classifies opportunity types (directional, volatility, risk_event_tradeable, uncertainty_chop)
- Adjusts confidence/leverage/threshold — **does not** auto-ban trading on war/Fed headlines
- Missing news/flows reported as `sources_unavailable` — never fabricated

## ETF alert-only mode

- Runs in same bot cycle as crypto paper (dual-mode)
- Outputs watch / DCA / trim / swing entry alerts — **no orders**
- No Wealthsimple adapter; `live_orders_allowed: false` always

## Live-readiness & preflight

- `live_readiness`: checks config unlocks + paper metrics (60+ trades, PF ≥ 1.4, etc.)
- `live_preflight`: dry-run checklist; **never** auto-starts live
- `live_will_start: false` by design in current build

## Secret / public safety design

- Private repo: `.gitignore` + `scripts/secret_scan.py` before commit
- Public repo: only `dist_showcase/` contents — no strategy code
- Showcase: zero network, zero secrets, synthetic labels on every value

## Why live trading is locked

Real money requires: explicit env token, config flags, API keys, passing paper gates, SL/TP support, no duplicate processes, withdrawal disabled on key. Demo/showcase never touches this path.

## Public showcase vs private repo

| | Public `malparibot-showcase` | Private `malparibot` |
|--|------------------------------|----------------------|
| Source | `showcase.py` + docs | Full engine |
| Data | Hardcoded synthetic | Real feeds + paper state |
| Trading | None | Paper default |
| Live | Impossible | Gated OFF |
| Purpose | Explain architecture safely | Research + paper trial |

## How to demo to an engineer

```bash
python showcase.py              # public
python -m trading_bot.showcase  # private (same UI)
python -m trading_bot.showcase --json
```

Then offer to walk through `docs/ARCHITECTURE.md` and answer Q&A from `docs/INTERVIEW_TALK_TRACK.md`.
