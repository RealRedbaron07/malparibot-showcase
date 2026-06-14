# Public Showcase / Demo

This repository is the **public face** of MalpariBot. It is deliberately limited to
a self-contained demo so the project can be shown publicly **without exposing or
licensing the real implementation**.

> DEMO / PAPER / **NOT FINANCIAL ADVICE**. No live orders are ever placed. No API
> keys are required or read. No profit is guaranteed.

## Run it

```bash
python showcase.py
```

No dependencies, no configuration, no network access.

## Architecture shown (the real code is private)

- crypto paper trading engine (default PAPER; live OFF and locked)
- risk manager (cost/fee/drawdown/liquidation/symbol-side gates)
- PnL-gated model selection (accuracy is diagnostic only)
- walk-forward evaluation (refuses fake promotion)
- macro / news / technical market regime analyzer
- crypto thesis & horizon layer (scalp .. multi-week macro swing)
- ETF alert-only mode (no live, no Wealthsimple execution)
- paper hedge advisor (alert-only, safety-gated)
- live-readiness checker + preflight (read-only; never auto-starts live)

## Safety guarantees

- Synthetic / clearly-labelled demo numbers only.
- Never connects to an exchange, never places orders, never withdraws.
- Never prints real API keys or account balances.
- ETF/Wealthsimple output is alert-only; there is no live broker adapter.
- Live trading remains OFF unless explicitly unlocked (in the private repo) via
  env + config + readiness gates.

## Licensing

Proprietary, All Rights Reserved. See [`LICENSE`](../LICENSE). Source visibility
does not grant any right to copy, fork, reuse, train on, or redistribute.
