"""Cash Mutuality Contour — formalize reciprocity into tables and contours.

Friends and partners work through the system, not personal trust agreements.
You see flows, they see their obligations.
Payment for operational shell (subscription like Allo), coordination fee,
percentage from conducted purchases, access to deeper contours.
AI computes the bridge, monitors SLA, risks of counterparties,
optimal volumes and routes. Not a separate product — the thing that makes
volume purchase manageable.

No yield promised. No exchange orders from core.
"""

from __future__ import annotations

from typing import Any

from backend.contours import store


def _tid(t: str | None) -> str:
    return (t or "public").strip() or "public"


def open_cash_table(
    *,
    tenant_id: str,
    project_id: str,
    parties: list[str],
    shell_fee: float = 0.0,
) -> dict[str, Any]:
    """Create or update the mutual cash table for a project."""
    row = store.upsert(
        tenant_id,
        "cash_tables",
        {
            "id": f"ct_{project_id}",
            "project_id": project_id,
            "parties": parties[:12],
            "shell_fee": float(shell_fee),
            "inflows": [],
            "obligations": [],
            "payable": [],
            "bridge_computed": False,
            "yield_promised": False,
        },
    )
    store.audit(tenant_id, "cash.table_opened", {"project_id": project_id, "parties": len(parties)})
    return {"ok": True, "table": row}


def record_inflow(
    tenant_id: str,
    project_id: str,
    from_party: str,
    amount: float,
    note: str = "",
) -> dict[str, Any]:
    table = store.get(tenant_id, "cash_tables", f"ct_{project_id}")
    if not table:
        return {"ok": False, "error": "no_cash_table"}
    entry = {
        "id": store.new_id("in_"),
        "from": from_party,
        "amount": float(amount),
        "note": note[:400],
        "ts": store.now_iso(),
    }
    table.setdefault("inflows", []).append(entry)
    store.upsert(tenant_id, "cash_tables", table)
    store.audit(tenant_id, "cash.inflow", {"project_id": project_id, "amount": amount})
    return {"ok": True, "entry": entry}


def record_obligation(
    tenant_id: str,
    project_id: str,
    party: str,
    amount: float,
    due: str = "",
    note: str = "",
) -> dict[str, Any]:
    table = store.get(tenant_id, "cash_tables", f"ct_{project_id}")
    if not table:
        return {"ok": False, "error": "no_cash_table"}
    entry = {
        "id": store.new_id("ob_"),
        "party": party,
        "amount": float(amount),
        "due": due,
        "note": note[:400],
        "status": "open",
        "ts": store.now_iso(),
    }
    table.setdefault("obligations", []).append(entry)
    store.upsert(tenant_id, "cash_tables", table)
    return {"ok": True, "entry": entry}


def compute_bridge(tenant_id: str, project_id: str) -> dict[str, Any]:
    """What came in → what is due → what can be paid."""
    table = store.get(tenant_id, "cash_tables", f"ct_{project_id}")
    if not table:
        return {"ok": False, "error": "no_cash_table"}
    inflows = sum(float(e.get("amount") or 0) for e in table.get("inflows") or [])
    obligations = sum(float(e.get("amount") or 0) for e in table.get("obligations") or [] if e.get("status") != "paid")
    payable = max(0.0, inflows - obligations)
    table["bridge"] = {
        "inflows_total": round(inflows, 2),
        "obligations_open": round(obligations, 2),
        "payable_now": round(payable, 2),
        "computed_at": store.now_iso(),
    }
    table["bridge_computed"] = True
    store.upsert(tenant_id, "cash_tables", table)
    store.audit(tenant_id, "cash.bridge", {"project_id": project_id, "payable": payable})
    return {"ok": True, "bridge": table["bridge"]}


def shell_subscription(
    tenant_id: str,
    project_id: str,
    monthly: float = 50.0,
    coordination_pct: float = 0.0,
) -> dict[str, Any]:
    """Payment for operational shell, not for the good itself."""
    return {
        "ok": True,
        "shell": {
            "project_id": project_id,
            "monthly_fee": monthly,
            "coordination_pct": coordination_pct,
            "deeper_contours": "by_access",
            "note": "Shell fee separate from product. No yield.",
        },
        "yield_promised": False,
    }


def partner_contour_view(tenant_id: str, project_id: str, party: str) -> dict[str, Any]:
    """What a partner sees: their obligations and relevant flows."""
    table = store.get(tenant_id, "cash_tables", f"ct_{project_id}")
    if not table:
        return {"ok": False, "error": "no_cash_table"}
    my_obs = [e for e in table.get("obligations") or [] if e.get("party") == party]
    relevant_in = [e for e in table.get("inflows") or [] if e.get("from") == party or party in str(e.get("note") or "")]
    return {
        "ok": True,
        "party": party,
        "my_obligations": my_obs,
        "relevant_inflows": relevant_in,
        "bridge_visible": table.get("bridge") if table.get("bridge_computed") else None,
        "personal_trust": False,
    }
