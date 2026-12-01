"""Supply line inside the operational engine.

Prompt 1611: IN → OUT → REALIZE, no yield, no exchange order, eval floor stays.
Post 2026-11-30: a B2B network and connected devices. Capital is for an asset.
The shell note: a concrete good now, chips or the preventive line fails.

This module is the calculation the engine was missing:
  si workflow            → ideas
  consulting             → solutions
  product optimization   → devices
It counts volume, route, SLA, counterparty risk and the bridge.
It does not promise a day rate and it does not place an order.
"""

from __future__ import annotations

import re
from typing import Any

from backend.core.levels import raise_levels
from backend.core.product_eval import THRESHOLD

VERSION = "2.9.3"

PRACTICE = (
    ("si_workflow", ("workflow", "воркфлоу", "си ", " si", "генерац"), "ideas"),
    ("consulting", ("консалт", "consult", "решени"), "solutions"),
    ("product_optimization", ("оптим", "хими", "энерг", "устрой", "device", "преобраз", "трансформ"), "devices"),
)

# Sides named by the 2026-11-30 post. Detection, not a ranking of people.
SIDES = (
    ("youth", ("18", "молод", "young", "студент")),
    ("capital_for_assets", ("капитал", "capital", "актив", "asset")),
    ("b2b", ("b2b", "б2б", "поставк", "сеть клиент", "client network")),
)

DEVICES = ("chemistry", "energy", "converter", "transformer", "memory", "processing", "network")
DEVICE_WORDS = {
    "chemistry": ("хими", "chem"),
    "energy": ("энерг", "energy", "квт", "watt"),
    "converter": ("преобраз", "converter"),
    "transformer": ("трансформ", "transformer"),
    "memory": ("памят", "memory"),
    "processing": ("обработ", "processing"),
    "network": ("сет", "network"),
}

GOODS = {
    "supplements": ("бад", "supplement"),
    "restaurant": ("ресторан", "restaurant"),
    "wine": ("вино", "wine"),
    "candy": ("конфет", "candy"),
    "fish": ("рыб", "fish"),
}

WAIT = ("биткоин", "bitcoin", "полгода", "пол года", "подожд")
HANDSHAKE = ("на доверии", "handshake", "просто договори")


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


def practice_of(text: str) -> dict[str, str]:
    low = _low(text)
    for name, words, opens in PRACTICE:
        if _has(low, words):
            return {"practice": name, "opens": opens}
    return {"practice": "unspecified", "opens": "none"}


def sides_of(text: str) -> dict[str, Any]:
    low = _low(text)
    found = [name for name, words in SIDES if _has(low, words)]
    return {
        "found": found,
        "primary": found[0] if found else "unseen",
        "ranked": False,
    }


def devices_of(text: str) -> list[str]:
    low = _low(text)
    return [name for name, words in DEVICE_WORDS.items() if _has(low, words)]


def good_of(text: str) -> str:
    low = _low(text)
    for name, words in GOODS.items():
        if _has(low, words):
            return name
    return ""


def models_of(text: str, numbers: list[float]) -> list[dict[str, Any]]:
    """Fill a model only when its inputs are already in the text."""
    low = _low(text)
    rows: list[dict[str, Any]] = []
    if _has(low, ("коэф", "ratio", "преобраз")) and len(numbers) >= 2:
        rows.append(
            {
                "id": "conversion",
                "out": round(numbers[0] * numbers[1], 6),
                "inputs": numbers[:2],
                "invented": False,
            }
        )
    if _has(low, ("энерг", "energy", "мощност")) and len(numbers) >= 2:
        rows.append(
            {
                "id": "energy",
                "out": round(numbers[0] * numbers[1], 6),
                "inputs": numbers[:2],
                "invented": False,
            }
        )
    if _has(low, ("масс", "mass", "потер")) and len(numbers) >= 2:
        rows.append(
            {
                "id": "mass",
                "out": round(numbers[0] - numbers[1], 6),
                "inputs": numbers[:2],
                "invented": False,
            }
        )
    return rows


def bridge_of(text: str, numbers: list[float]) -> dict[str, Any]:
    labeled = _labeled_table(text)
    if labeled is not None:
        came, due, payable = labeled
    elif len(numbers) >= 3:
        came, due, payable = numbers[0], numbers[1], numbers[2]
    else:
        return {"open": False, "reason": "three_numbers_missing", "yield_column": False}
    if min(came, due, payable) < 0 or payable > came:
        return {
            "open": False,
            "reason": "table_does_not_meet",
            "in": came,
            "due": due,
            "payable": payable,
            "yield_column": False,
        }
    return {
        "open": True,
        "in": came,
        "due": due,
        "payable": payable,
        "yield_column": False,
    }


def _labeled_table(text: str) -> tuple[float, float, float] | None:
    low = _low(text)
    found: dict[str, float] = {}
    for key, words in (
        ("in", ("пришло", "приход")),
        ("due", ("должно", "долг")),
        ("payable", ("можно заплатить", "можно")),
    ):
        for word in words:
            match = re.search(rf"{word}\D{{0,16}}(\d+(?:[.,]\d+)?)", low)
            if match:
                found[key] = float(match.group(1).replace(",", "."))
                break
    if len(found) < 3:
        return None
    return found["in"], found["due"], found["payable"]


def compute(text: str) -> dict[str, Any]:
    """One pass over a client text. Attached by the request pipeline."""
    raw = (text or "").strip()
    low = _low(raw)
    numbers = _numbers(raw)
    practice = practice_of(raw)
    devices = devices_of(raw)
    good = good_of(raw)
    waiting = _has(low, WAIT)
    handshake = _has(low, HANDSHAKE)
    named_party = bool(re.search(r"(партн|клиент|сторон|who\b|person)", low))
    sla_named = _has(low, ("sla", "понедельник", "срок"))
    route = good or (devices[0] if devices else "")
    risk = "high" if (not named_party or handshake or waiting) else "named"
    bridge = bridge_of(raw, numbers)
    opened = bool(route) and not waiting and not handshake and named_party and (bridge["open"] or bool(numbers))
    if practice["opens"] == "devices" and not devices and not good:
        opened = False
    row = {
        "ok": True,
        "version": VERSION,
        "eval_floor": THRESHOLD,
        "floor_lowered": False,
        "yield_promised": False,
        "exchange_orders": False,
        "orders_placed": 0,
        "day_rate_promised": False,
        "prosperity_promised": False,
        "practice": practice,
        "sides": sides_of(raw),
        "devices": devices,
        "good": good,
        "route": route,
        "volume": numbers[0] if numbers else None,
        "sla": "named" if sla_named else "missing",
        "risk": risk,
        "bridge": bridge,
        "models": models_of(raw, numbers),
        "opened": opened,
        "reason": "" if opened else _reason(waiting, handshake, named_party, route, practice),
    }
    row["levels"] = raise_levels(raw, row)
    return row


def _reason(waiting: bool, handshake: bool, named_party: bool, route: str, practice: dict[str, str]) -> str:
    if waiting:
        return "wait_is_not_a_supply"
    if handshake:
        return "handshake_is_not_a_table"
    if not named_party:
        return "counterparty_not_named"
    if practice["opens"] == "devices" and not route:
        return "device_not_named"
    if not route:
        return "route_not_named"
    return "incomplete"


def attach_supply(out: dict[str, Any], text: str) -> dict[str, Any]:
    """Add the supply line to a pipeline result. Does not replace other zones."""
    if isinstance(out, dict):
        line = compute(text)
        out["supply_line"] = line
        out["levels"] = line.get("levels") or {}
    return out
