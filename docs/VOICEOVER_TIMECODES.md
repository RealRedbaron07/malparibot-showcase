# MalpariBot — Voiceover Timecodes

Map narration to `python showcase.py --slow` sections (~1.2s pause each).

| Time | Section ID | Showcase section | Say (summary) |
|------|------------|------------------|---------------|
| 0:00–0:20 | intro | 01 Project title | Demo only, not advice, no live orders |
| 0:20–0:50 | architecture | 02 Architecture | Pipeline diagram + components list |
| 0:50–1:30 | crypto + risk | 03–04 Candidates + risk gate | Short-term vs swing; cost rejection |
| 1:30–2:10 | pnl | 10 PnL-gated promotion | Staged candidate, walk-forward gate |
| 2:10–2:50 | macro + swing | 05–06 Macro + horizons | Opportunity not fear; trail vs avoid |
| 2:50–3:30 | hedge + etf | 07–08 Hedge + ETF | Paper hedge alert; ETF alert-only |
| 3:30–4:00 | live + safety | 09 + 11 Live + secret scan | live_will_start=false; public repo safety |
| 4:00–4:30 | closing | 12 Closing | Private engine, paper default, thanks |

**Compact mode** (`--compact`): skip sections 04, 05, 10, 11 — adjust to ~2:30 total.

**Recording tip:** Use `--slow --pause-sec 2.0` for more narration room.
