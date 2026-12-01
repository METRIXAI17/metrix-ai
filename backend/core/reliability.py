"""Reliability layer for Metrix AI engine.

Handles «дрочеры и тараканы» — people who do not inform actions,
retreat, and do not want to show themselves.
Dominant sides of subscribers are recorded; non-signalers stay outside.
No chasing. Explicit moves only open the shell.

Integrates with cash tables, process OS, pure_vehicle community.
"""

from __future__ import annotations

from typing import Any

from backend.contours import store


def _tid(t: str | None) -> str:
    return (t or "public").strip() or "public"


def record_signal(
    tenant_id: str,
    party: str,
    signal_type: str,
    strength: float = 1.0,
    note: str = "",
) -> dict[str, Any]:
    """Explicit signal from a subscriber. Absence is not a signal."""
    row = store.upsert(
        tenant_id,
        "reliability_signals",
        {
            "id": store.new_id("sig_"),
            "party": party,
            "type": signal_type[:60],
            "strength": float(strength),
            "note": note[:400],
            "ts": store.now_iso(),
        },
    )
    store.audit(tenant_id, "reliability.signal", {"party": party, "type": signal_type})
    return {"ok": True, "signal": row}


def dominant_sides(tenant_id: str, party: str) -> dict[str, Any]:
    """What sides dominate for this subscriber (based on explicit signals)."""
    signals = [
        s for s in store.load_all(tenant_id, "reliability_signals")
        if s.get("party") == party
    ]
    if not signals:
        return {
            "ok": True,
            "party": party,
            "dominant": "unknown",
            "signals": 0,
            "outside": True,
            "note": "No explicit signals. Stays outside. No chase.",
        }
    # Simple tally
    types: dict[str, float] = {}
    for s in signals:
        t = str(s.get("type") or "other")
        types[t] = types.get(t, 0) + float(s.get("strength") or 1)
    dominant = max(types, key=types.get) if types else "unknown"
    return {
        "ok": True,
        "party": party,
        "dominant": dominant,
        "sides": types,
        "signals": len(signals),
        "outside": False,
        "shell_open": len(signals) >= 2,
    }


def flaky_status(tenant_id: str, party: str) -> dict[str, Any]:
    """Detect retreating / non-informing pattern."""
    signals = [
        s for s in store.load_all(tenant_id, "reliability_signals")
        if s.get("party") == party
    ]
    recent = signals[-5:] if signals else []
    ghost_score = 0.0
    if not recent:
        ghost_score = 1.0
    else:
        # If last signals are weak or absent types
        weak = sum(1 for s in recent if float(s.get("strength") or 0) < 0.5)
        ghost_score = weak / max(1, len(recent))
    return {
        "ok": True,
        "party": party,
        "ghost_score": round(ghost_score, 2),
        "flaky": ghost_score > 0.6,
        "action": "require_explicit_signal" if ghost_score > 0.4 else "continue",
        "chase": False,
        "note": "Non-informers and retreaters stay outside the shell.",
    }


def subscriber_contour(
    tenant_id: str,
    party: str,
    *,
    project_id: str | None = None,
) -> dict[str, Any]:
    """Optimized view of dominant sides stuffed into the contour."""
    sides = dominant_sides(tenant_id, party)
    flaky = flaky_status(tenant_id, party)
    cash_view = None
    if project_id:
        try:
            from backend.contours.cash_mutuality import partner_contour_view

            cash_view = partner_contour_view(tenant_id, project_id, party)
        except Exception:
            cash_view = {"ok": False}
    return {
        "ok": True,
        "party": party,
        "dominant_sides": sides,
        "reliability": flaky,
        "cash_contour": cash_view,
        "shell_access": sides.get("shell_open") and not flaky.get("flaky"),
        "yield_promised": False,
    }
