"""Metrix SI. Three rooms, one circle, no yield.

Research is a general trend note. Consulting is took / process / sold.
The sale is a named realization, not a promise of return.
The trader is paper. Crypto and the American resource market are names of a scan,
not an order. Content meaning is empty on purpose: the two product tests
do not pretend a text suddenly means something.
"""

from __future__ import annotations

import hashlib
import secrets
from typing import Any

from backend.core.product_eval import THRESHOLD

NAME = "Metrix"
ACCOUNTS = ("karimmetrix", "IVRazor_MyJ")
AGENTS = ("researcher", "consultant", "seller", "trader", "manager")
PRODUCTS = ("research_workflow", "project_solutions")


def board() -> dict[str, Any]:
    return {
        "name": NAME,
        "rooms": list(PRODUCTS) + ["product_optimization"],
        "yield_promised": False,
        "orders_placed": 0,
    }


def profile() -> dict[str, Any]:
    """How Karim Metrix is addressed. The old address was a concept. This one is a buyer."""
    return {
        "handle": "karimmetrix",
        "also_watch": list(ACCOUNTS),
        "address": "a living buyer of a named product",
        "not_address": "a concept on a screen",
        "strategy": (
            "Research names the trend. Consulting takes one process and sells the step. "
            "The sale is the product in a person's hands."
        ),
        "wild_conclusions": [
            "waiting out a price is not a product",
            "a counterparty is a named party, not a star count",
            "a hidden code is an access code, not a hidden system",
        ],
    }


def research(text: str) -> dict[str, Any]:
    note = (text or "").strip()[:240]
    return {
        "product": "research_workflow",
        "kind": "general_trend",
        "accounts": list(ACCOUNTS),
        "note": note,
        "price": None,
        "content_meaning": "",
        "yield_promised": False,
        "orders_placed": 0,
    }


def solutions(text: str) -> dict[str, Any]:
    """Took, processed, sold. Consulting. The third number on the board is the star price."""
    return {
        "product": "project_solutions",
        "steps": ["took", "process", "sold"],
        "accent": "consulting",
        "note": (text or "").strip()[:240],
        "content_meaning": "",
        "yield_promised": False,
        "orders_placed": 0,
    }


def sale(text: str) -> dict[str, Any]:
    """Product optimization is a named sale, not a market prophecy."""
    return {
        "product": "product_optimization",
        "means": "named_sale",
        "note": (text or "").strip()[:240],
        "market_realization": "only when the party and the good are named",
        "content_meaning": "",
        "yield_promised": False,
        "orders_placed": 0,
    }


def trader(market: str) -> dict[str, Any]:
    """Paper scan. American resource market or crypto. Never a live order."""
    name = (market or "").strip().lower()
    if name not in ("crypto", "us_resources"):
        return {
            "product": "trader",
            "open": False,
            "reason": "market_not_named",
            "paper": True,
            "orders_placed": 0,
            "yield_promised": False,
        }
    return {
        "product": "trader",
        "open": True,
        "market": name,
        "region": "us" if name == "us_resources" else "crypto",
        "paper": True,
        "live": False,
        "source": "robots scan, not this call",
        "orders_placed": 0,
        "yield_promised": False,
        "content_meaning": "",
    }


def issue_code(seed: str) -> dict[str, Any]:
    """A connection code for the bot or the mini app. Shown once. The board does not list it."""
    raw = secrets.token_hex(3)
    digest = hashlib.sha256(f"{seed}:{raw}".encode()).hexdigest()[:16]
    return {
        "hidden": True,
        "code": raw,
        "hash": digest,
        "opens": "tg://metrixsibot",
        "modes": list(PRODUCTS) + ["product_optimization"],
        "stored_secret": False,
    }


def manage(waves: list[dict[str, Any]]) -> list[dict[str, str]]:
    seats = {
        "research_workflow": "researcher",
        "project_solutions": "consultant",
        "product_optimization": "seller",
        "trader": "trader",
    }
    rows = [{"wave": w.get("product", ""), "agent": seats.get(w.get("product", ""), "manager")} for w in waves]
    rows.append({"wave": "circle", "agent": "manager"})
    return rows


def harness(text: str) -> dict[str, Any]:
    from backend.core.pure_vehicle.harness import read_note

    card = read_note("research", text or "тренд без числа")
    return {"loaded": True, "weights": False, "card": card, "content_meaning": ""}


def circle(text: str) -> dict[str, Any]:
    """One circle. Waves are the two products plus the sale and a paper trader."""
    waves = [research(text), solutions(text), sale(text), trader("crypto")]
    return {
        "name": NAME,
        "profile": profile(),
        "waves": waves,
        "agents": manage(waves),
        "harness": harness(text),
        "board": board(),
        "code": issue_code(text or NAME),
        "content_meaning": "",
        "meaning_promised": False,
        "eval_floor": THRESHOLD,
        "floor_lowered": False,
        "yield_promised": False,
        "orders_placed": 0,
    }


def chat() -> str:
    """Same operational rooms. No prices on this surface."""
    return (
        "Metrix\n"
        "1. Исследование тренда.\n"
        "2. Взял, процесс, продал.\n"
        "3. Названная продажа. Трейдер бумажный. Ордера нет.\n"
        "Доход не обещается."
    )


def redeem(code: str, issued: dict[str, Any]) -> dict[str, Any]:
    """The code matches the one just issued. A wrong code does not open a room."""
    ok = bool(code) and code == (issued or {}).get("code")
    return {"ok": ok, "modes": list(PRODUCTS) if ok else [], "orders_placed": 0, "yield_promised": False}
