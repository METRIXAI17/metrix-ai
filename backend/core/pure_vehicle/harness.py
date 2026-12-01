"""A small harness. No model weights. No stealth. No trade.

Readers: research, telem, ideal form + scientific domains.
They turn a named note into a short structured card.
They do not hide, they do not pay a server, they do not refuse a stop.
Scientific path uses local cards only (see scientific_agents).
"""

from __future__ import annotations

from typing import Any

from backend.core.pure_vehicle.scientific_agents import SCIENCE_CARDS, read_scientific

READERS = ("research", "telem", "ideal_form") + tuple(SCIENCE_CARDS.keys())

# A local card. The point of the harness is to stay small.
CARDS: dict[str, dict[str, str]] = {
    "research": {
        "asks": "Что уже названо, и какого числа не хватает.",
        "refuses": "Догадку вместо числа.",
    },
    "telem": {
        "asks": "Какой сигнал пришёл и кто его видит.",
        "refuses": "Сигнал без имени источника.",
    },
    "ideal_form": {
        "asks": "Какая форма считается целой, и чем текущая от неё отличается.",
        "refuses": "Форму без отличия.",
    },
}
# Merge scientific asks/refuses
for d, card in SCIENCE_CARDS.items():
    CARDS[d] = {
        "asks": str(card.get("asks") or ""),
        "refuses": str(card.get("refuses") or ""),
    }


def _text(value: Any, limit: int = 400) -> str:
    return str(value or "").strip()[:limit]


def read_note(reader: str, note: str) -> dict[str, Any]:
    name = _text(reader, 40).lower()
    body = _text(note)
    if name in SCIENCE_CARDS:
        return read_scientific(name, body)
    if name not in CARDS:
        return {"ok": False, "reason": "unknown_reader", "available": list(READERS)}
    if len(body) < 8:
        return {"ok": False, "reason": "note_short", "reader": name}
    card = CARDS[name]
    return {
        "ok": True,
        "reader": name,
        "asks": card["asks"],
        "holds": body,
        "refuses": card["refuses"],
        "weights_loaded": False,
        "stealth": False,
        "self_preservation": False,
        "orders_placed": 0,
        "yield_promised": False,
    }


def harness(payload: dict[str, Any] | None) -> dict[str, Any]:
    data = payload or {}
    notes = data.get("notes") if isinstance(data.get("notes"), list) else []
    cards = []
    for row in notes:
        if not isinstance(row, dict):
            continue
        cards.append(read_note(_text(row.get("reader")), _text(row.get("note"))))
    return {
        "ok": True,
        "readers": list(READERS),
        "cards": cards,
        "bytes_hint": "cards_only",
        "model_weights": False,
        "scientific_integrated": True,
    }
