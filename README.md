# MalpariBot — Public Showcase

> **Proprietary — All Rights Reserved.** This is a *source-visible* showcase, **not**
> open source. No permission is granted to copy, fork, reuse, train on, or build on
> this material. See [`LICENSE`](LICENSE). The real trading engine is kept in a
> separate **private** repository and is **not** included here.

A safe, public demonstration of the MalpariBot architecture. It contains **only a
self-contained demo with synthetic output** — none of the proprietary strategy,
model, risk, or execution code lives in this repo.

> DEMO / PAPER / **NOT FINANCIAL ADVICE**. No live orders. No API keys required.
> No profit is guaranteed.

## Run the demo

```bash
python showcase.py                 # full ~5 min terminal walkthrough
python showcase.py --compact       # short ~2 min version
python showcase.py --slow          # section pauses for screen recording
python showcase.py --json          # machine-readable synthetic payload
```

Or use the convenience wrapper:

```bash
./run_showcase.sh                  # macOS / Linux
.\run_showcase.ps1                 # Windows PowerShell
```

No dependencies. No network. No API keys.

## Demo documentation

| Doc | Purpose |
|-----|---------|
| [`docs/DEMO_GUIDE.md`](docs/DEMO_GUIDE.md) | How to run and explain (2 / 5 / 10 min) |
| [`docs/TECHNICAL_WALKTHROUGH.md`](docs/TECHNICAL_WALKTHROUGH.md) | Engineer deep dive |
| [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) | Pipeline diagram, private vs public |
| [`docs/RECORDING_GUIDE.md`](docs/RECORDING_GUIDE.md) | Screen recording checklist |
| [`docs/VOICEOVER_SCRIPT.md`](docs/VOICEOVER_SCRIPT.md) | Narration script (EN + TR) |
| [`docs/VOICEOVER_TIMECODES.md`](docs/VOICEOVER_TIMECODES.md) | Timecode map |
| [`docs/DEMO_STORYBOARD.md`](docs/DEMO_STORYBOARD.md) | Visual storyboard |
| [`docs/INTERVIEW_TALK_TRACK.md`](docs/INTERVIEW_TALK_TRACK.md) | Pitches and Q&A |

That's it — there are no dependencies and nothing to configure. A static example of
the structured output is in [`samples/demo_output.sample.json`](samples/demo_output.sample.json).

### Sample terminal output

```text
======================================================================
  MalpariBot — PUBLIC SHOWCASE (DEMO / PAPER)
  Synthetic data. NOT FINANCIAL ADVICE. No live orders. No real keys.
======================================================================

Architecture:
  - crypto paper trading engine (default PAPER, live OFF and locked)
  - risk manager (cost/fee/drawdown/liquidation/symbol-side gates)
  - PnL-gated model selection (accuracy is diagnostic only)
  ...

-- Sample crypto candidates (DEMO) --------------------------------
   BTCUSDT  regime=breakout   horizon=short_term      action=trade_candidate  dir=favor_long  exit=normal_tp_sl
   ETHUSDT  regime=uptrend    horizon=multi_day_swing action=swing_alert      dir=favor_long  exit=trail_winner

-- Sample ETF alerts (DEMO, alert-only) ---------------------------
   SPY  action='consider DCA'  horizon=weeks  live_orders=False

-- Live readiness (DEMO) ------------------------------------------
   ready=False  live_will_start=False
```

## What it demonstrates

- The system architecture (paper engine, risk gates, PnL-gated model selection,
  walk-forward evaluation, macro/news/technical regime analyzer, crypto thesis &
  horizon layer, ETF alert-only mode, paper hedge advisor, live-readiness checker).
- Sample crypto candidates with short-term vs swing classification and
  thesis-aware exit styles (synthetic).
- A sample paper hedge recommendation (alert-only; never doubles exposure,
  averages down, or martingales).
- A sample ETF alert (alert-only, no leverage, no shorting, no live execution).
- A sample rejected trade (cost/fee gate).
- A sample **blocked** live-readiness status (live trading is OFF and locked).

## What this repo intentionally does NOT contain

- No strategy logic, no model code, no risk-manager internals, no live execution
  adapter, no tuned configuration, no API integration.
- No secrets, keys, balances, logs, or trading state.

The full engine is private. This showcase exists purely to describe the project
publicly without exposing or licensing the real implementation.

## Safety / design principles

- PAPER is the default; live trading is OFF and locked behind explicit unlocks
  and paper-performance readiness gates.
- Models are promoted PnL-first; accuracy/val_loss are diagnostic only.
- ETF/Wealthsimple-style mode is alert-only; there is no live broker adapter and
  none is faked.
- No martingale, no averaging down, no size-up after losses.

See [`docs/PUBLIC_SHOWCASE.md`](docs/PUBLIC_SHOWCASE.md) and [`docs/DEMO_GUIDE.md`](docs/DEMO_GUIDE.md) for the full demo walkthrough, recording guide, and interview talk track.
