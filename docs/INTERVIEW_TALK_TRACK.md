# MalpariBot — Interview Talk Track

> Safe to share publicly. No performance claims.

## 30-second pitch

"I built MalpariBot, a PnL-first crypto futures **paper-trading** research bot. It promotes models only after walk-forward profit checks — not accuracy — and rejects trades that can't clear fees on small capital. Live trading is locked behind multiple gates. There's a public demo repo with synthetic data; the real engine is private."

## 60-second pitch

Add: "It runs dual-mode: crypto paper execution plus ETF alert-only analysis in the same cycle. A regime layer combines technicals, macro context, and volume — treating big news as a classified opportunity, not an automatic stop. Risk includes symbol-side gates, drawdown breakers, and PnL-gated checkpointing. I can demo it in under five minutes with `python showcase.py`."

## 2-minute technical pitch

Add: "Architecture: OHLCV → features → model → regime/thesis layer → risk manager → paper or alert output → monitor and JSON logs. Online retrains stage `candidate_model.pt`; promotion requires holdout PnL and walk-forward stability checks. Backtests include spread and slippage in execution drag. Public showcase is a standalone script with no proprietary imports; secret scan blocks `.env` and weights before commit. ETF mode never fakes broker execution."

---

## Q&A — likely software engineer questions

**How do you avoid overfitting?**  
Walk-forward evaluation on unseen windows, promotion guards against single lucky folds and compounding dependency, and symbol-side rolling gates on live paper outcomes. Accuracy is tracked but not used for promotion.

**How do you prevent fake model promotion?**  
`pnl_gated_checkpoint`: val_loss improvements stage a candidate; `best_model.pt` is untouched until holdout + walk-forward metrics pass. Config flag `allow_accuracy_only_promotion: false`.

**How do you handle fees and slippage?**  
Backtester and paper path model taker fees plus spread/slippage bps; promotion guard uses all-in execution drag. Risk manager rejects trades below min expected net after costs.

**Why paper mode?**  
Default safe research loop; collects real gate metrics before any live unlock. Live requires explicit env token, config, API keys, and paper-performance thresholds.

**How do you protect live trading?**  
`live_trading_enabled: false`, `allow_live_orders: false`, readiness checker, preflight dry-run, SL/TP bracket requirement on live path, `live_will_start: false` in demo. No auto-start.

**How is the public showcase safe?**  
Separate repo with only `showcase.py` + docs; hardcoded synthetic data; no network; no imports from private packages; secret scan on commit; private repo stays private.

**How would you improve it next?**  
More walk-forward history on production machine, untrack committed `venv/`, optional ETF forward-return alert scoring, richer news source integration with honest `sources_unavailable`, and longer paper trial before considering live gates.

**Does it make money?**  
Not proven. Paper trial is for measurement. Demo numbers are synthetic. No profit guarantee.

---

## Red flags to avoid in interviews

- Claiming live profitability without data
- Saying "AI guarantees" or "always wins"
- Showing private repo or real API keys on screen
- Calling it open source (it's proprietary showcase + private engine)
