"""MalpariBot — PUBLIC SHOWCASE (self-contained demo).

Standalone: imports NO proprietary strategy/trading code. All values are
synthetic demo data. No network, no API keys, no live orders.

  python showcase.py
  python showcase.py --compact
  python showcase.py --slow
  python showcase.py --json
  python showcase.py --slow --no-pause   # for tests / CI

DEMO / PAPER / NOT FINANCIAL ADVICE.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from typing import Any, Dict, List, Optional

BANNER = "=" * 70

ARCHITECTURE = [
    "crypto paper trading engine (default PAPER, live OFF and locked)",
    "risk manager (cost/fee/drawdown/liquidation/symbol-side gates)",
    "PnL-gated model selection (accuracy is diagnostic only)",
    "walk-forward evaluation (refuses fake promotion on thin history)",
    "macro / news / technical market regime analyzer",
    "crypto thesis & horizon layer (scalp .. multi-week macro swing)",
    "ETF alert-only mode (no live, no Wealthsimple execution)",
    "paper hedge advisor (alert-only, safety-gated)",
    "live-readiness checker + preflight (read-only, never auto-starts live)",
    "secret scan + git auto-update helpers (refuse secrets before commit)",
]

DEMO_DATA: Dict[str, Any] = {
    "disclaimer": "DEMO / PAPER / NOT FINANCIAL ADVICE / NO PROFIT GUARANTEE",
    "mode": "paper",
    "live_enabled": False,
    "crypto_candidates": [
        {
            "symbol": "BTCUSDT", "regime": "breakout", "macro": "risk_event_tradeable",
            "horizon": "short_term", "action": "trade_candidate", "direction": "favor_long",
            "exit_style": "normal_tp_sl", "catalyst": "technical_breakout",
        },
        {
            "symbol": "ETHUSDT", "regime": "uptrend", "macro": "directional_opportunity",
            "horizon": "multi_day_swing", "action": "swing_alert", "direction": "favor_long",
            "exit_style": "trail_winner", "catalyst": "trend_continuation",
        },
        {
            "symbol": "SOLUSDT", "regime": "volatile_chop", "macro": "uncertainty_chop",
            "horizon": "no_trade", "action": "avoid_new_entries", "direction": "neutral",
            "exit_style": "no_change", "catalyst": "mixed",
        },
    ],
    "risk_gate_example": {
        "symbol": "DOGEUSDT", "side": "LONG", "blocked": True,
        "reason": "expected_net_below_floor", "detail": "TP net $0.04 < min $0.08 after fees",
    },
    "macro_regime_example": {
        "btc_24h_pct": 2.1, "classification": "directional_opportunity",
        "note": "Fed dovish headline + BTC breakout + volume confirmation (DEMO)",
        "action": "favor_long", "leverage_multiplier": 0.95,
    },
    "hedge_example": {
        "primary_side": "LONG", "unrealized_pnl_usd": 0.40, "thesis_score": 0.78,
        "decision": "hedge_alert", "reason": "paper_only_hedge_alert (no execution)",
    },
    "etf_alerts": [
        {"symbol": "SPY", "action": "consider DCA", "horizon": "weeks", "live_orders": False},
        {"symbol": "QQC.TO", "action": "consider swing entry", "horizon": "weeks", "live_orders": False},
        {"symbol": "CASH.TO", "action": "watch (defensive)", "horizon": "months", "live_orders": False},
    ],
    "pnl_gated_promotion": {
        "candidate_staged": True, "val_loss_improved": True, "promoted": False,
        "reason": "walk-forward holdout PF 0.92 < gate 1.05 (DEMO)",
        "accuracy_diagnostic_only": True,
    },
    "live_readiness": {
        "ready": False, "live_will_start": False,
        "blocked_by": [
            "config_live_trading_enabled", "env_live_confirmation",
            "api_credentials_present", "min_closed_paper_trades", "min_profit_factor",
        ],
    },
    "secret_scan": {"status": "ok", "files_checked": 8, "note": "refuses .env, *.pt, logs, trade CSVs"},
}


def _section_title(num: int, title: str) -> str:
    return f"-- [{num:02d}] {title} " + "-" * max(4, 58 - len(title))


def build_sections(*, compact: bool = False) -> List[tuple]:
    """Return (section_id, heading, lines) tuples."""
    d = DEMO_DATA
    sections: List[tuple] = []

    sections.append(("intro", _section_title(1, "Project title & safety warning"), [
        BANNER,
        "  MalpariBot — PUBLIC SHOWCASE (DEMO / PAPER)",
        "  Synthetic data. NOT FINANCIAL ADVICE. No live orders. No real keys.",
        "  Real engine is PRIVATE. This repo is a safe demo shell only.",
        BANNER,
    ]))

    sections.append(("architecture", _section_title(2, "Architecture overview"), [
        "  Data / demo input",
        "       -> regime analyzer (technical + macro/news + volume)",
        "       -> signal / thesis classifier (horizon + action)",
        "       -> risk manager (cost, fee, drawdown, symbol-side gates)",
        "       -> paper execution OR alert-only output (ETF)",
        "       -> monitor / reports / alerts",
        "       -> PnL-gated learning loop (walk-forward promotion gate)",
        "",
        "  Components:",
        *[f"    - {x}" for x in ARCHITECTURE],
    ]))

    sections.append(("crypto", _section_title(3, "Crypto paper candidate (DEMO)"), [
        "  Short-term vs swing with thesis-aware exit style:",
        *[
            f"    {c['symbol']:>8}  regime={c['regime']:<13} macro={c['macro']:<22} "
            f"horizon={c['horizon']:<18} exit={c['exit_style']}"
            for c in d["crypto_candidates"]
        ],
    ]))

    if not compact:
        sections.append(("risk", _section_title(4, "Risk gate example (DEMO)"), [
            f"    {d['risk_gate_example']['symbol']} {d['risk_gate_example']['side']} BLOCKED: "
            f"{d['risk_gate_example']['reason']}",
            f"    detail: {d['risk_gate_example']['detail']}",
            "    (fee-aware sizing rejects trades that cannot clear costs on ~$20 paper capital)",
        ]))

        sections.append(("macro", _section_title(5, "Macro/news regime (DEMO)"), [
            f"    BTC 24h: +{d['macro_regime_example']['btc_24h_pct']:.1f}%  "
            f"classification={d['macro_regime_example']['classification']}",
            f"    {d['macro_regime_example']['note']}",
            f"    action={d['macro_regime_example']['action']}  "
            f"lev_mult={d['macro_regime_example']['leverage_multiplier']}",
            "    Big news is opportunity when confirmed — not an automatic trading ban.",
        ]))

    sections.append(("swing", _section_title(6 if not compact else 4, "Short-term vs swing (DEMO)"), [
        "    BTCUSDT  horizon=short_term       -> normal TP/SL, tighter max hold",
        "    ETHUSDT  horizon=multi_day_swing  -> trail winner, longer hold if thesis valid",
        "    SOLUSDT  horizon=no_trade         -> avoid new entries in volatile chop",
    ]))

    sections.append(("hedge", _section_title(7 if not compact else 5, "Hedge/hold recommendation (DEMO)"), [
        f"    primary={d['hedge_example']['primary_side']}  "
        f"uPnL=${d['hedge_example']['unrealized_pnl_usd']:.2f}  "
        f"thesis={d['hedge_example']['thesis_score']:.2f}",
        f"    decision={d['hedge_example']['decision']} — {d['hedge_example']['reason']}",
        "    Never doubles exposure, averages down, or martingales.",
    ]))

    sections.append(("etf", _section_title(8 if not compact else 6, "ETF alert-only (DEMO)"), [
        "  No leverage, no shorting, no Wealthsimple/live execution:",
        *[
            f"    {e['symbol']:>8}  action='{e['action']}'  horizon={e['horizon']:<7} "
            f"live_orders={e['live_orders']}"
            for e in d["etf_alerts"]
        ],
    ]))

    sections.append(("live", _section_title(9 if not compact else 7, "Live-readiness BLOCKED (DEMO)"), [
        f"    ready={d['live_readiness']['ready']}  "
        f"live_will_start={d['live_readiness']['live_will_start']}",
        f"    blocked_by={', '.join(d['live_readiness']['blocked_by'])}",
        "    Live requires env + config unlocks AND paper-performance gates.",
    ]))

    if not compact:
        sections.append(("pnl", _section_title(10, "PnL-gated model promotion (DEMO)"), [
            f"    candidate_staged={d['pnl_gated_promotion']['candidate_staged']}  "
            f"val_loss_improved={d['pnl_gated_promotion']['val_loss_improved']}  "
            f"promoted={d['pnl_gated_promotion']['promoted']}",
            f"    reason: {d['pnl_gated_promotion']['reason']}",
            f"    accuracy_diagnostic_only={d['pnl_gated_promotion']['accuracy_diagnostic_only']}",
        ]))

        sections.append(("safety", _section_title(11, "Public safety / secret scan (DEMO)"), [
            f"    secret_scan={d['secret_scan']['status']}  "
            f"files_checked={d['secret_scan']['files_checked']}",
            f"    {d['secret_scan']['note']}",
            "    Public repo: no strategy code, no .env, no weights, no trade logs.",
        ]))

    sections.append(("closing", _section_title(12 if not compact else 8, "Closing summary"), [
        BANNER,
        "  DEMO complete. PAPER default. Live OFF. ETF alert-only.",
        "  No profit guarantee. Real engine is private — not licensed for reuse.",
        BANNER,
    ]))

    return sections


def run_showcase(
    *,
    compact: bool = False,
    slow: bool = False,
    pause_sec: float = 1.2,
    no_pause: bool = False,
) -> List[str]:
    lines: List[str] = []
    for _sid, heading, body in build_sections(compact=compact):
        if lines:
            lines.append("")
        lines.append(heading)
        lines.extend(body)
        if slow and not no_pause:
            for ln in body:
                print(ln)
            print("")
            time.sleep(pause_sec)
    if slow and not no_pause:
        return lines  # already printed
    for _sid, heading, body in build_sections(compact=compact):
        if lines and not slow:
            pass
    # Non-slow path: build all at once
    if not (slow and not no_pause):
        lines = []
        for _sid, heading, body in build_sections(compact=compact):
            if lines:
                lines.append("")
            lines.append(heading)
            lines.extend(body)
    return lines


def to_json(*, compact: bool = False) -> Dict[str, Any]:
    out = dict(DEMO_DATA)
    out["compact"] = compact
    out["sections"] = [sid for sid, _, _ in build_sections(compact=compact)]
    return out


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="MalpariBot public showcase (standalone)")
    parser.add_argument("--compact", action="store_true", help="Shorter demo (~2 min)")
    parser.add_argument("--slow", action="store_true", help="Print section-by-section with pauses")
    parser.add_argument("--no-pause", action="store_true", help="With --slow: no sleep (tests/CI)")
    parser.add_argument("--json", action="store_true", help="Emit JSON instead of terminal demo")
    parser.add_argument("--pause-sec", type=float, default=1.2, help="Pause between sections in --slow")
    args = parser.parse_args(argv)

    if args.json:
        print(json.dumps(to_json(compact=args.compact), indent=2))
        return 0

    if args.slow:
        for _sid, heading, body in build_sections(compact=args.compact):
            print(heading)
            for ln in body:
                print(ln)
            print("")
            if not args.no_pause:
                time.sleep(args.pause_sec)
        return 0

    for line in run_showcase(compact=args.compact):
        print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
