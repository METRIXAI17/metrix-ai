"""Operational shell 2.9.3. A living person, a concrete good, a table both sides can see.

Money is named by the lane it came from. A named lane is not a promise of a day rate.
The shell is what is paid for. The good is separate.
Chips are the preventive line. If a required chip is missing, the line does not pass.
Devices are equipment: chemistry, energy, converters. Not a medical claim.
People who do not show the move stay outside. The table does not chase them.
No yield. No exchange order. Contour 2.7 is not rewritten.
"""

from __future__ import annotations

from typing import Any

from backend.core.levels import raise_levels
from backend.core.product_eval import THRESHOLD

VERSION = "2.9.3"
CODENAME = "SHELL"
ASSEMBLY_PRICE = 250_000
DEAL_LEVEL = "separate"

FLOWS = (
    "bridge",
    "projects",
    "networks",
    "investments",
    "table",
    "resource",
    "force",
)

# What a person can receive now. Not a wait.
CONCRETE = {
    "supplements": "бады",
    "restaurant": "ресторан",
    "wine": "вино",
    "candy": "конфеты",
    "fish": "рыба",
}

WAIT_WORDS = ("биткоин", "bitcoin", "полгода", "пол года", "подожд", "later")

# Chips. Each one is a named part of the preventive line.
CHIPS: tuple[dict[str, str], ...] = (
    {"id": "turnover", "group": "keep", "line": "Поддерживание оборотов"},
    {"id": "api", "group": "keep", "line": "Запросы к интерфейсу"},
    {"id": "security", "group": "keep", "line": "Система безопасности: манёвр доступа, не броня"},
    {"id": "assets", "group": "keep", "line": "Связь активов"},
    {"id": "research", "group": "terminal", "line": "Ресерч"},
    {"id": "ideal_form", "group": "terminal", "line": "Данные о представлениях идеальной формы"},
    {"id": "sensors", "group": "watch", "line": "Датчики мониторинга"},
    {"id": "bots", "group": "watch", "line": "Связь ботов"},
    {"id": "state", "group": "memory", "line": "Сохранение состояния"},
    {"id": "memory", "group": "memory", "line": "Память"},
    {"id": "processing", "group": "compute", "line": "Обработка данных"},
    {"id": "auxiliary", "group": "compute", "line": "Вспомогательные и другие компоненты"},
    {"id": "network", "group": "compute", "line": "Сеть"},
    {"id": "solutions", "group": "supply", "line": "Решения для поставки"},
    {"id": "deals", "group": "supply", "line": "Структурирование сделок"},
)

DEVICES: tuple[dict[str, str], ...] = (
    {"id": "chemistry", "line": "Модуль химии", "kind": "equipment"},
    {"id": "energy", "line": "Модуль энергетики", "kind": "equipment"},
    {"id": "converter", "line": "Преобразователь", "kind": "equipment"},
    {"id": "transformer", "line": "Трансформатор", "kind": "equipment"},
    {"id": "memory", "line": "Память", "kind": "equipment"},
    {"id": "processing", "line": "Обработка данных", "kind": "equipment"},
    {"id": "auxiliary", "line": "Вспомогательные компоненты", "kind": "equipment"},
    {"id": "network", "line": "Сетевой узел", "kind": "equipment"},
    {"id": "regeneration", "line": "Регенерация как имя задачи устройства, не лечение", "kind": "named_task"},
    {"id": "physical_security", "line": "Физическая сохранность узла: доступ, журнал, состояние", "kind": "it_maneuver"},
)

# Which practice opens which shelf.
PRACTICE = {
    "si_workflow": "ideas",
    "consulting": "solutions",
    "product_optimization": "devices",
}

SHELL_FEE_KINDS = frozenset({"coordination", "assembly", "access"})


def _text(value: Any, limit: int = 240) -> str:
    return str(value or "").strip()[:limit]


def _num(value: Any) -> float | None:
    if isinstance(value, bool) or value is None or value == "":
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def _rows(value: Any) -> list[dict[str, Any]]:
    if not isinstance(value, list):
        return []
    return [row for row in value if isinstance(row, dict)]


def concrete_good(body: dict[str, Any] | None) -> dict[str, Any]:
    """A named good for a living person, now. A wait is not a good."""
    row = body or {}
    kind = _text(row.get("kind")).lower()
    person = _text(row.get("person"), 80)
    for key, label in CONCRETE.items():
        if kind in (key, label):
            if not person:
                return {"admit": False, "reason": "no_person", "kind": key}
            if _has_wait(_text(row.get("note"))):
                return {"admit": False, "reason": "wait_is_not_a_good", "kind": key}
            return {
                "admit": True,
                "kind": key,
                "label": label,
                "person": person,
                "when": "now",
                "computer_is_not_the_good": True,
            }
    return {"admit": False, "reason": "not_a_concrete_good", "kind": kind}


def _has_wait(text: str) -> bool:
    low = text.lower()
    return any(word in low for word in WAIT_WORDS)


def flows(rows: list[dict[str, Any]]) -> dict[str, Any]:
    """Name where a sum came from. Do not turn a named sum into a day rate."""
    kept: list[dict[str, Any]] = []
    for row in rows:
        lane = _text(row.get("lane")).lower()
        if lane not in FLOWS:
            continue
        amount = _num(row.get("amount"))
        if amount is None:
            continue
        kept.append({"lane": lane, "amount": amount, "promised_per_day": False})
    return {
        "lines": kept,
        "known": [row["lane"] for row in kept],
        "day_rate_promised": False,
    }


def reciprocity(rows: list[dict[str, Any]]) -> dict[str, Any]:
    """Both sides see the same three columns. A handshake does not open the shell."""
    lines: list[dict[str, Any]] = []
    for row in rows:
        if bool(row.get("handshake_only")):
            continue
        who = _text(row.get("who"), 80)
        if not who:
            continue
        came = _num(row.get("in"))
        due = _num(row.get("due"))
        payable = _num(row.get("payable"))
        if came is None or due is None or payable is None:
            continue
        lines.append(
            {
                "who": who,
                "in": came,
                "due": due,
                "payable": payable,
                "sees_own_line": True,
            }
        )
    return {
        "lines": lines,
        "trust_handshake": False,
        "both_sides": len(lines) >= 2,
        "yield_column": False,
    }


def appearance(body: dict[str, Any] | None) -> dict[str, Any]:
    """A person who does not show the move stays outside. Nobody is chased."""
    row = body or {}
    shown = bool(row.get("shown"))
    return {
        "shown": shown,
        "inside": shown,
        "chase": False,
        "reason": "" if shown else "move_not_shown",
    }


def chips_of(body: dict[str, Any] | None) -> dict[str, Any]:
    """Preventive line. A missing required chip means the line did not pass."""
    row = body or {}
    present = {str(item) for item in (row.get("present") or [])}
    required = [chip["id"] for chip in CHIPS if chip["group"] in ("keep", "supply", "memory")]
    missing = [chip for chip in required if chip not in present]
    held = [
        {"id": chip["id"], "line": chip["line"], "group": chip["group"]}
        for chip in CHIPS
        if chip["id"] in present
    ]
    return {
        "catalog": [chip["id"] for chip in CHIPS],
        "held": held,
        "missing_required": missing,
        "preventive_passed": not missing,
        "it_maneuver": "security" in present,
        "self_preservation": False,
        "stealth": False,
    }


def devices_of(asked: Any) -> dict[str, Any]:
    wanted = {str(item) for item in (asked or [])}
    if not wanted:
        wanted = {row["id"] for row in DEVICES if row["kind"] == "equipment"}
    chosen = [row for row in DEVICES if row["id"] in wanted]
    return {
        "lines": chosen,
        "medical_claim": False,
        "orders_placed": 0,
    }


def practice_map(name: str) -> dict[str, Any]:
    key = _text(name).lower()
    shelf = PRACTICE.get(key)
    if not shelf:
        return {"open": False, "reason": "unknown_practice"}
    return {"open": True, "practice": key, "opens": shelf}


def shell_fee(body: dict[str, Any] | None) -> dict[str, Any]:
    """A fee for the shell. Not a return on the good."""
    row = body or {}
    kind = _text(row.get("kind")).lower()
    if kind not in SHELL_FEE_KINDS:
        return {"open": False, "reason": "fee_not_named", "yield_promised": False}
    amount = _num(row.get("amount"))
    if kind == "assembly":
        amount = ASSEMBLY_PRICE if amount is None else amount
    if amount is None or amount <= 0:
        return {"open": False, "reason": "fee_empty", "yield_promised": False}
    return {
        "open": True,
        "kind": kind,
        "amount": amount,
        "for": "shell",
        "not_for": "the_good",
        "deal_level": DEAL_LEVEL,
        "yield_promised": False,
    }


def run_shell(payload: dict[str, Any] | None) -> dict[str, Any]:
    data = payload or {}
    asked = data.get("eval_floor")
    ignored = False
    if asked is not None:
        try:
            ignored = float(asked) < THRESHOLD
        except (TypeError, ValueError):
            ignored = True
    person = appearance(data.get("person") if isinstance(data.get("person"), dict) else {})
    good = concrete_good(data.get("good") if isinstance(data.get("good"), dict) else {})
    table = reciprocity(_rows(data.get("table")))
    chip = chips_of(data.get("chips") if isinstance(data.get("chips"), dict) else {})
    opened = person["inside"] and good["admit"] and chip["preventive_passed"] and bool(table["lines"])
    first = (table["lines"] or [{}])[0]
    note = " ".join(
        [
            str((data.get("good") or {}).get("person") or ""),
            str((data.get("good") or {}).get("kind") or ""),
            str(data.get("practice") or ""),
        ]
    )
    hint = (
        f"{note} партнёр пришло {first.get('in', '')} "
        f"должно {first.get('due', '')} можно {first.get('payable', '')}"
    )
    levels = raise_levels(
        hint,
        {
            "route": good.get("kind") or "",
            "volume": first.get("in"),
            "bridge": {
                "open": bool(table["lines"]),
                "in": first.get("in"),
                "due": first.get("due"),
                "payable": first.get("payable"),
            },
        },
    )
    return {
        "ok": True,
        "version": VERSION,
        "codename": CODENAME,
        "does_not_rewrite": "2.7",
        "eval_floor": THRESHOLD,
        "floor_lowered": False,
        "floor_request_ignored": ignored,
        "yield_promised": False,
        "exchange_orders": False,
        "orders_placed": 0,
        "day_rate_promised": False,
        "lesson": "concrete_good_for_a_living_person_now",
        "opened": opened,
        "good": good,
        "flows": flows(_rows(data.get("flows"))),
        "table": table,
        "person": person,
        "chips": chip,
        "devices": devices_of(data.get("devices")),
        "practice": practice_map(_text(data.get("practice") or "product_optimization")),
        "fee": shell_fee(data.get("fee") if isinstance(data.get("fee"), dict) else {}),
        "computer_is_not_the_remedy": True,
        "levels": levels,
    }
