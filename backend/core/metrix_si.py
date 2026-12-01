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

NAME = "Metrix SI"
STAR_USD = 0.013  # assumption, Telegram star to the maker, not a market quote

# Prices the board may say. Stars for research. Dollars for consulting.
# $10_000 is also shown as a star count, using the assumption above.
PRICES = {
    "research_workflow": {"stars": 35_000, "usd": None, "month": False},
    "project_solutions": {"usd": 2_500, "stars": None, "month": False},
    "counterparty_stars": {"usd": 10_000, "stars": round(10_000 / STAR_USD), "month": False},
    "si_month": {"usd": 50, "stars": round(50 / STAR_USD), "month": True},
}

# What one request is assumed to cost. Local is the engine on the server.
# Short and long are external model calls. The month ends when the sum reaches the price.
REQUEST_COST = {"local": 0.002, "short": 0.05, "long": 1.5}

ACCOUNTS = ("karimmetrix", "IVRazor_MyJ")
AGENTS = ("researcher", "consultant", "seller", "trader", "manager")
PRODUCTS = ("research_workflow", "project_solutions")


def _stars_for(usd: float) -> int:
    return int(round(usd / STAR_USD))


def board() -> dict[str, Any]:
    month = PRICES["si_month"]["usd"]
    ceilings = {kind: int(month / cost) for kind, cost in REQUEST_COST.items()}
    return {
        "name": NAME,
        "prices": PRICES,
        "star_usd_assumed": STAR_USD,
        "ten_thousand_in_stars": PRICES["counterparty_stars"]["stars"],
        "request_cost_usd": REQUEST_COST,
        "month_usd": month,
        "requests_until_month_is_spent": ceilings,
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
            "The sale is the product in a person's hands. Stars and dollars are prices, not a return."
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
        "price": PRICES["research_workflow"],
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
        "price_usd": PRICES["project_solutions"]["usd"],
        "counterparty_stars": PRICES["counterparty_stars"],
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
    """Simplified bot text. Same three rooms. Prices named. No return."""
    prices = board()
    caps = prices["requests_until_month_is_spent"]
    return (
        "Metrix SI\n"
        "1. Исследование тренда. 35 000 звёзд. @karimmetrix · @IVRazor_MyJ\n"
        "2. Решения: взял, процесс, продал. Консалтинг. 2 500 $.\n"
        "   Контрагент на доске: 10 000 $ звёздами "
        f"({prices['ten_thousand_in_stars']} звёзд при {STAR_USD} $ за звезду, это допущение).\n"
        "3. Оптимизация продукта — это названная продажа, не обещание дохода.\n"
        "Трейдер: крипто и американский рынок ресурсов. Бумага. Ордера нет.\n"
        "Месяц: 50 $. Запросы кончаются, когда их цена доходит до цены месяца: "
        f"локальный ход ~{caps['local']}, короткий внешний ~{caps['short']}, длинный ~{caps['long']}.\n"
        "Код доступа приходит после запроса. На доске его нет."
    )


def redeem(code: str, issued: dict[str, Any]) -> dict[str, Any]:
    """The code matches the one just issued. A wrong code does not open a room."""
    ok = bool(code) and code == (issued or {}).get("code")
    return {"ok": ok, "modes": list(PRODUCTS) if ok else [], "orders_placed": 0, "yield_promised": False}
