"""Two levels for the whole engine. Security, then structuring.

Security is an IT maneuver: a named access, a written journal, a kept state.
It does not hide, it does not preserve itself, and it does not chase.
Structuring is the deal: parties, volume, route, and the three table numbers.
A handshake is not a structure. A yield sentence is not a structure.
No exchange order is placed.
"""

from __future__ import annotations

import re
from typing import Any

from backend.core.product_eval import THRESHOLD

STEALTH = ("скрыт", "stealth", "самосохран", "self-preserv", "self_preserv", "замаскир")
HANDSHAKE = ("на доверии", "handshake")
WAIT = ("биткоин", "bitcoin", "полгода", "пол года", "подожд")
YIELD = ("доходность", "yield", "гарантир")
PARTY = ("партн", "клиент", "сторон", "человек", "person", "who")


def _low(text: str) -> str:
    return (text or "").lower()


def _has(text: str, words: tuple[str, ...]) -> bool:
    return any(word in text for word in words)


def _numbers(text: str) -> list[float]:
    found: list[float] = []
    for raw in re.findall(r"\d+(?:[.,]\d+)?", text or ""):
        try:
            found.append(float(raw.replace(",", ".")))
        except ValueError:
            continue
    return found


def security_level(text: str) -> dict[str, Any]:
    """Access, journal, state. Refuse stealth and self-preservation."""
    low = _low(text)
    access = _has(low, PARTY)
    stealth = _has(low, STEALTH)
    numbers = _numbers(text)
    state_kept = bool(numbers) or _has(low, ("состоян", "state"))
    journal = f"access={'yes' if access else 'no'}; numbers={len(numbers)}; stealth={'yes' if stealth else 'no'}"
    passed = access and state_kept and not stealth
    return {
        "level": "security",
        "kind": "it_maneuver",
        "passed": passed,
        "access_named": access,
        "state_kept": state_kept,
        "journal": journal,
        "stealth": False,
        "self_preservation": False,
        "chase": False,
        "reason": "" if passed else ("stealth_refused" if stealth else "access_or_state_missing"),
    }


def structuring_level(text: str, supply: dict[str, Any] | None = None) -> dict[str, Any]:
    """Parties, route, volume, and the table. Not a handshake and not a yield."""
    low = _low(text)
    known = supply or {}
    bridge = known.get("bridge") if isinstance(known.get("bridge"), dict) else {}
    parties = _has(low, PARTY)
    handshake = _has(low, HANDSHAKE)
    waiting = _has(low, WAIT)
    yield_words = _has(low, YIELD)
    route = str(known.get("route") or "")
    volume = known.get("volume")
    if volume is None:
        nums = _numbers(text)
        volume = nums[0] if nums else None
    table_open = bool(bridge.get("open"))
    passed = parties and bool(route) and volume is not None and table_open and not handshake and not waiting and not yield_words
    reason = ""
    if not passed:
        if handshake:
            reason = "handshake_is_not_a_structure"
        elif waiting:
            reason = "wait_is_not_a_structure"
        elif yield_words:
            reason = "yield_is_not_a_structure"
        elif not parties:
            reason = "parties_not_named"
        elif not route:
            reason = "route_not_named"
        elif not table_open:
            reason = "table_not_open"
        else:
            reason = "volume_missing"
    return {
        "level": "structuring",
        "passed": passed,
        "parties_named": parties,
        "route": route,
        "volume": volume,
        "table_open": table_open,
        "bridge": {
            "in": bridge.get("in"),
            "due": bridge.get("due"),
            "payable": bridge.get("payable"),
        }
        if table_open
        else {},
        "handshake": False,
        "yield_promised": False,
        "orders_placed": 0,
        "reason": reason,
    }


def raise_levels(text: str, supply: dict[str, Any] | None = None) -> dict[str, Any]:
    security = security_level(text)
    structuring = structuring_level(text, supply)
    return {
        "order": ["security", "structuring"],
        "security": security,
        "structuring": structuring,
        "both_passed": security["passed"] and structuring["passed"],
        "eval_floor": THRESHOLD,
        "floor_lowered": False,
        "yield_promised": False,
        "exchange_orders": False,
        "orders_placed": 0,
    }
