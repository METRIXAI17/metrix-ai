"""Metrix SI. Two products run. Neither grows a content meaning. No live order."""

from backend.core.metrix_si import board, chat, circle, redeem, trader


def test_two_products_have_no_content_meaning_and_no_order():
    out = circle("тренд по @karimmetrix")
    products = [w for w in out["waves"] if w["product"] in ("research_workflow", "project_solutions")]
    assert len(products) == 2
    assert out["content_meaning"] == ""
    assert out["meaning_promised"] is False
    assert all(w["content_meaning"] == "" for w in out["waves"])
    assert out["orders_placed"] == 0
    assert out["yield_promised"] is False
    assert out["harness"]["weights"] is False
    assert {row["agent"] for row in out["agents"]} >= {"researcher", "consultant", "manager", "trader"}
    assert out["code"]["hidden"] is True
    assert redeem(out["code"]["code"], out["code"])["ok"] is True
    assert redeem("nope", out["code"])["ok"] is False


def test_prices_month_ceiling_and_paper_trader():
    prices = board()
    assert prices["prices"]["research_workflow"]["stars"] == 35_000
    assert prices["prices"]["project_solutions"]["usd"] == 2_500
    assert prices["prices"]["counterparty_stars"]["usd"] == 10_000
    assert prices["prices"]["si_month"]["usd"] == 50
    caps = prices["requests_until_month_is_spent"]
    assert caps["local"] > caps["short"] > caps["long"]
    assert caps["long"] == 33
    paper = trader("crypto")
    assert paper["paper"] is True
    assert paper["orders_placed"] == 0
    assert trader("forex")["open"] is False
    assert "35 000" in chat()
    assert "Ордера нет" in chat()
