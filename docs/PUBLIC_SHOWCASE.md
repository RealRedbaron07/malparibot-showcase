# Public Showcase / Demo

A safe way to demonstrate MalpariBot publicly (e.g. on GitHub) **without exposing
any secrets, API keys, account balances, private logs, or live positions**.

> DEMO / PAPER / **NOT FINANCIAL ADVICE**. No live orders are ever placed by
> showcase or demo commands. No API keys are required or read.

## Run it

```bash
# One-shot architecture + sample outputs (synthetic data only)
python -m trading_bot.showcase

# Or the wrapper scripts
./scripts/showcase.sh           # macOS/Linux
.\scripts\showcase.ps1          # Windows PowerShell
```

Additional safe demos:

```bash
python -m trading_bot.market_alerts --demo    # dual-mode regime + alerts (synthetic)
python -m trading_bot.etf_analysis --demo      # ETF alert-only (synthetic)
python -m trading_bot.live_readiness --demo    # readiness report (always "blocked" in demo)
python -m trading_bot.live_preflight --dry-run # preflight, places NO orders
```

## What the showcase shows

- Architecture: crypto paper engine, risk manager, PnL-gated model selection,
  walk-forward evaluation, symbol-side gates, macro/news/technical regime
  analyzer, ETF alert-only mode, and the live-readiness checker.
- Example crypto candidates with short-term vs swing classification.
- A sample hedge/hold recommendation (alert-only, no execution).
- A sample ETF alert (alert-only, no leverage, no shorting).
- A sample rejected-trade reason (cost gate).
- A sample **blocked** live-readiness status (live stays OFF and locked).

## Safety guarantees

- Synthetic / clearly-labelled demo numbers only.
- Never connects to an exchange, never places orders, never withdraws.
- Never prints real API keys or account balances.
- ETF/Wealthsimple output is alert-only; there is no live broker adapter.
- Live trading remains OFF unless explicitly unlocked via env + config + readiness
  gates (documented in `docs/PNL_FIRST_OPERATOR_GUIDE.md` and `.env.example`).

## What must never be committed

`.env`, API keys/secrets, `LIVE_TRADING_CONFIRMATION`, `*.pt` model weights,
`trading_bot/logs/`, `data_cache/`, `paper_trades.csv`, `closed_trades.csv`,
`trade_metrics_history.json`, `trading_bot/reports/`, and any account/state data.
`scripts/git_auto_update.*` enforces this via `scripts/secret_scan.py`.
