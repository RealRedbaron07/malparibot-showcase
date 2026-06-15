# MalpariBot — Architecture

> Safe conceptual overview. No proprietary source in this document.

## Pipeline (text diagram)

```
Market data (Binance public / yfinance)     [PRIVATE: real feeds]
        |
        v
Feature builder + regime analyzer           [technical + macro/news + volume]
        |
        v
Signal / thesis classifier                  [horizon: scalp .. macro swing]
        |
        v
Risk manager                                [cost, fee, DD, liq, symbol-side]
        |
        +--> Paper execution (crypto)       [PRIVATE: LiveTrader paper mode]
        |
        +--> Alert-only output (ETF)        [no broker adapter]
        |
        v
Monitor / scan_status / market_alerts       [JSON-safe reports]
        |
        v
PnL-gated learning loop                     [walk-forward promotion gate]
```

## Private repo modules (real implementation)

| Area | Location (private) | Role |
|------|-------------------|------|
| Main loop | `trading_bot/trade_bot.py` | Scan, paper trades, retrain hooks |
| Execution | `trading_bot/live_trader.py` | Paper + gated live Binance USD-M |
| Risk | `trading_bot/risk_manager.py` | Sizing, gates, breakers |
| Model | `trading_bot/model.py` | LSTM; PnL-gated checkpoint staging |
| Evaluation | `trading_bot/walk_forward.py` | Walk-forward PnL-first promotion |
| Regime | `strategy/market_regime_analyzer.py` | Technical + macro + volume |
| Thesis | `strategy/trade_thesis.py` | Hold/trail/hedge/exit advisory |
| ETF | `trading_bot/etf_analysis.py` | Alert-only analyzer |
| Live safety | `trading_bot/live_readiness.py`, `live_preflight.py` | Read-only gates |
| Showcase | `dist_showcase/showcase.py` | Standalone public demo |

## Public showcase modules (safe demo only)

| File | Role |
|------|------|
| `showcase.py` | Standalone terminal demo, synthetic data |
| `docs/*.md` | Walkthrough, recording, interview scripts |
| `samples/demo_output.sample.json` | Static JSON example |
| `LICENSE` | Proprietary, no reuse granted |

## What is mocked / synthetic in public mode

- All prices, PnL, PF, readiness metrics, and alerts
- No network calls, no API keys, no model inference
- No import of `strategy/` or `trading_bot/` private packages

## What is real in private mode

- Binance public OHLCV + optional authenticated live path (locked OFF)
- Paper trade simulation with fees, spread, slippage
- Model training/inference, walk-forward, symbol-side gate state
- Runtime logs and reports (gitignored, never in public repo)

## What is intentionally blocked

- Live trading unless: `live_trading_enabled`, `allow_live_orders`, env confirmation, readiness gates, preflight
- ETF/Wealthsimple live execution (no adapter; alert-only)
- Model promotion on accuracy alone (PnL-first gate required)
- Commits containing `.env`, weights, logs, trade CSVs (secret scan)
