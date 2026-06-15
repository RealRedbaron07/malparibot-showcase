# MalpariBot — Recording Guide

> Record a safe demo without exposing the private repo, secrets, or real account data.

## Recommended lengths

| Audience | Length | Command |
|----------|--------|---------|
| Recruiter / quick | 2–3 min | `python showcase.py --compact` |
| Software engineer | 5–8 min | `python showcase.py` |
| Deep technical | 8–12 min | Full showcase + browse public GitHub docs |

## Suggested tools

- **OBS Studio** (cross-platform, free)
- **QuickTime** (macOS: File → New Screen Recording)
- **Windows Game Bar** (Win+G) or **Clipchamp**
- **Loom** (optional; do not upload private repo)

## Before you record

- [ ] Close private repo windows, `.env`, logs, `scan_status.json`, monitor with real balances
- [ ] Use **public repo** clone or `dist_showcase/` only on screen
- [ ] Terminal font size 14–18, dark theme, wide window
- [ ] Disable notifications
- [ ] Test audio if doing voiceover live

## Terminal setup

**Window 1 — Public demo only:**

```bash
cd malparibot-showcase   # or dist_showcase/
python showcase.py --slow
```

**Optional Window 2 — Public GitHub in browser:**

- README, ARCHITECTURE.md, LICENSE (no private repo tab)

## Recording order (5-minute engineer demo)

1. **0:00** — Show public GitHub README (10s)
2. **0:10** — Terminal: run `python showcase.py --slow` (or pre-record with `--slow`)
3. **0:20–1:00** — Section 01–02: safety + architecture (voiceover)
4. **1:00–2:00** — Sections 03–06: crypto, risk, macro, swing horizons
5. **2:00–3:00** — Sections 07–08: hedge + ETF alert-only
6. **3:00–4:00** — Sections 09–11: live blocked, PnL gate, secret scan
7. **4:00–4:30** — Section 12 closing + "real code is private, paper default"

## What NOT to show

- Private `RealRedbaron07/malparibot` repo (unless blurred)
- `.env`, API keys, Binance dashboard, real balances
- `paper_trades.csv`, `scan_status.json`, model weights
- Windows path with your username if sensitive

## What NOT to say

- "It makes money" / "guaranteed returns"
- Specific live account performance unless verified and intended
- "This is open source" (it's proprietary showcase)

## Blur / hide

- Browser bookmarks, email, other tabs
- Terminal history with `export BINANCE_API_KEY=...`
- File explorer showing `venv/` or local paths

## Save transcript (optional)

```bash
./scripts/demo_transcript.sh          # macOS/Linux
.\scripts\demo_transcript.ps1        # Windows
```

Output: `docs/demo_transcript.md` (synthetic demo text only)

## After recording

- Review for accidental secret leaks before uploading
- Title: "MalpariBot — Paper Trading Research Demo (Synthetic)"
- Description: link to public showcase repo, note NOT FINANCIAL ADVICE

See also: `docs/VOICEOVER_SCRIPT.md`, `docs/VOICEOVER_TIMECODES.md`, `docs/DEMO_STORYBOARD.md`
