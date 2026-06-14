"""MalpariBot — PUBLIC SHOWCASE (self-contained demo).

This file is intentionally STANDALONE. It imports none of the proprietary
strategy/trading source. Every value below is hardcoded synthetic demo data used
only to illustrate the architecture. It never connects to an exchange, never
reads API keys, never places orders, and never prints real balances/positions.

Run:
  python showcase.py

DEMO / PAPER / NOT FINANCIAL ADVICE.
"""

from __future__ import annotations

BANNER = "=" * 70


ARCHITECTURE = [
    "crypto paper trading engine (default PAPER, live OFF and locked)",
    "risk manager (cost/fee/drawdown/liquidation/symbol-side gates)",
    "PnL-gated model selection (accuracy is diagnostic only)",
    "walk-forward evaluation (refuses fake promotion)",
    "macro / news / technical market regime analyzer",
    "crypto thesis & horizon layer (scalp .. multi-week macro swing)",
    "ETF alert-only mode (no live, no Wealthsimple execution)",
    "paper hedge advisor (alert-only, safety-gated)",
    "live-readiness checker + preflight (read-only, never auto-starts live)",
]

# --- Synthetic, clearly-labelled demo samples (NOT real signals) ------------- #
CRYPTO_CANDIDATES = [
    {
        "symbol": "BTCUSDT", "regime": "breakout", "horizon": "short_term",
        "action": "trade_candidate", "direction": "favor_long",
        "exit_style": "normal_tp_sl", "catalyst": "technical_breakout",
    },
    {
        "symbol": "ETHUSDT", "regime": "uptrend", "horizon": "multi_day_swing",
        "action": "swing_alert", "direction": "favor_long",
        "exit_style": "trail_winner", "catalyst": "trend_continuation",
    },
    {
        "symbol": "SOLUSDT", "regime": "volatile_chop", "horizon": "no_trade",
        "action": "avoid_new_entries", "direction": "neutral",
        "exit_style": "no_change", "catalyst": "mixed",
    },
]

ETF_ALERTS = [
    {"symbol": "SPY", "action": "consider DCA", "horizon": "weeks", "live_orders": False},
    {"symbol": "QQC.TO", "action": "consider swing entry", "horizon": "weeks", "live_orders": False},
    {"symbol": "XEQT.TO", "action": "watch", "horizon": "months", "live_orders": False},
    {"symbol": "CASH.TO", "action": "watch (defensive/cash-like)", "horizon": "months", "live_orders": False},
]

HEDGE_EXAMPLE = {
    "primary_side": "LONG", "primary_unrealized_pnl_usd": 0.40,
    "primary_thesis_score": 0.78, "opposite_short_term_signal": True,
    "decision": "hedge_alert", "reason": "paper_only_hedge_alert (no execution)",
}

REJECTED_TRADE = {
    "symbol": "BTCUSDT", "side": "SHORT",
    "reason": "expected_net_below_floor (cost/fee gate)",
}

LIVE_READINESS_BLOCKED = {
    "ready": False, "live_will_start": False,
    "blocked_by": [
        "config_live_trading_enabled", "env_live_confirmation",
        "api_credentials_present", "min_closed_paper_trades", "min_profit_factor",
    ],
}


def _lines() -> list:
    out = []
    out.append(BANNER)
    out.append("  MalpariBot — PUBLIC SHOWCASE (DEMO / PAPER)")
    out.append("  Synthetic data. NOT FINANCIAL ADVICE. No live orders. No real keys.")
    out.append("  Source-visible, proprietary. See LICENSE — no reuse permitted.")
    out.append(BANNER)
    out.append("")

    out.append("Architecture:")
    for item in ARCHITECTURE:
        out.append(f"  - {item}")
    out.append("")

    out.append("-- Sample crypto candidates (DEMO) --------------------------------")
    out.append("  Short-term vs swing classification with thesis-aware exits:")
    for c in CRYPTO_CANDIDATES:
        out.append(
            f"    {c['symbol']:>8}  regime={c['regime']:<13} "
            f"horizon={c['horizon']:<20} action={c['action']:<16} "
            f"dir={c['direction']:<11} exit={c['exit_style']}"
        )
    out.append("")

    out.append("-- Sample ETF alerts (DEMO, alert-only) ---------------------------")
    out.append("  No leverage, no shorting, no live/Wealthsimple execution:")
    for e in ETF_ALERTS:
        out.append(
            f"    {e['symbol']:>8}  action='{e['action']}'  "
            f"horizon={e['horizon']:<7} live_orders={e['live_orders']}"
        )
    out.append("")

    out.append("-- Sample hedge recommendation (DEMO, paper-only) -----------------")
    out.append(
        f"    primary={HEDGE_EXAMPLE['primary_side']} "
        f"uPnL=${HEDGE_EXAMPLE['primary_unrealized_pnl_usd']:.2f} "
        f"thesis_score={HEDGE_EXAMPLE['primary_thesis_score']:.2f}"
    )
    out.append(
        f"    decision={HEDGE_EXAMPLE['decision']} — {HEDGE_EXAMPLE['reason']}"
    )
    out.append("    (never doubles exposure, never averages down, never martingales)")
    out.append("")

    out.append("-- Sample rejected trade (DEMO) -----------------------------------")
    out.append(
        f"    {REJECTED_TRADE['symbol']} {REJECTED_TRADE['side']} "
        f"rejected: {REJECTED_TRADE['reason']}"
    )
    out.append("")

    out.append("-- Live readiness (DEMO) ------------------------------------------")
    out.append(
        f"    ready={LIVE_READINESS_BLOCKED['ready']}  "
        f"live_will_start={LIVE_READINESS_BLOCKED['live_will_start']}"
    )
    out.append(f"    blocked_by={', '.join(LIVE_READINESS_BLOCKED['blocked_by'])} ...")
    out.append("")

    out.append(BANNER)
    out.append("  DEMO complete. PAPER is default. Live trading is OFF and locked.")
    out.append("  This is a demo only — the real engine is private and not licensed for reuse.")
    out.append(BANNER)
    return out


def main() -> int:
    for line in _lines():
        print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
