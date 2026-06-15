# MalpariBot — Demo Guide

> **DEMO / PAPER / NOT FINANCIAL ADVICE / NO PROFIT GUARANTEE.**  
> This guide is safe for public GitHub. The real trading engine is **private**.

## What this project is

MalpariBot is a **PnL-first crypto futures paper-trading research bot** with:

- Fee-aware backtesting and walk-forward evaluation
- PnL-gated model promotion (accuracy is diagnostic only)
- Risk gates (cost, drawdown, liquidation, symbol-side)
- Dual-mode analysis: crypto paper trading + ETF alert-only research
- Macro/news/technical regime layer, swing/thesis/hedge-aware paper logic
- Live-readiness preflight (live stays **OFF** by default)

## What it is not

- Not a profit guarantee or financial advice
- Not live trading in demo/showcase mode
- Not a Wealthsimple or broker execution adapter (ETF mode is alert-only)
- Not open source — proprietary, All Rights Reserved

## How to run the showcase

**Public repo** (standalone, no dependencies):

```bash
python showcase.py
python showcase.py --compact    # ~2 minute walkthrough
python showcase.py --slow       # section pauses for screen recording
python showcase.py --json       # machine-readable demo payload
```

**Private repo** (same demo UI, delegates to `dist_showcase/`):

```bash
python -m trading_bot.showcase
python -m trading_bot.showcase --compact
./scripts/showcase.sh
.\scripts\showcase.ps1
```

## What the terminal output means

Each numbered section maps to a subsystem:

| Section | What it shows |
|--------|----------------|
| 01 | Safety banner — synthetic data, no live orders |
| 02 | Architecture pipeline (data → regime → risk → paper/alerts → learning) |
| 03 | Crypto paper candidates (short-term vs swing, DEMO symbols) |
| 04 | Risk gate rejection (cost/fee floor) |
| 05 | Macro/news regime (opportunity vs chop, DEMO) |
| 06 | Horizon comparison (scalp .. macro swing) |
| 07 | Paper hedge advisor (alert-only) |
| 08 | ETF alerts (alert-only, no live orders) |
| 09 | Live-readiness blocked (live_will_start=false) |
| 10 | PnL-gated promotion (candidate staged, not promoted) |
| 11 | Secret scan / public safety |
| 12 | Closing summary |

## Explain in 2 minutes (recruiter / quick intro)

1. "I built a paper-trading research bot for crypto futures with strict risk gates."
2. Run `python showcase.py --compact`.
3. Point at architecture: "Data goes through regime analysis and risk gates before any paper trade."
4. Point at live-readiness: "Live is locked behind config, env confirmation, and paper-performance gates."
5. Close: "Showcase is synthetic; real code is private. No profit claims."

## Explain in 5 minutes (software engineer)

1. Run full `python showcase.py`.
2. Architecture + data flow (section 02).
3. PnL-gated promotion vs accuracy (section 10) — walk-forward must pass.
4. Macro/news as opportunity classifier, not fear switch (section 05).
5. ETF alert-only parallel mode (section 08).
6. Secret scan + split public/private repos (section 11).

## Explain in 10 minutes (deep technical)

Follow `docs/TECHNICAL_WALKTHROUGH.md` and `docs/ARCHITECTURE.md`.  
Record with `docs/RECORDING_GUIDE.md` and optional `docs/VOICEOVER_SCRIPT.md`.

## Related docs

- `docs/TECHNICAL_WALKTHROUGH.md` — engineer-focused deep dive
- `docs/ARCHITECTURE.md` — modules, mocks, blocked paths
- `docs/RECORDING_GUIDE.md` — screen recording checklist
- `docs/VOICEOVER_SCRIPT.md` — narration script
- `docs/INTERVIEW_TALK_TRACK.md` — pitches and Q&A
