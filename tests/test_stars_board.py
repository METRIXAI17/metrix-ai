"""Rubles are gone from the public board. Stars invoices do not use Tribute."""

from telegram_app.catalog import OFFERS, invoice_args, paradigm, stars_board, stars_from_usd


def test_luxury_and_mass_are_stars_and_the_invoice_is_direct():
    assert stars_from_usd(50) == 3846
    for key in ("files", "nodes", "private", "dev", "lux_research", "lux_process", "lux_sales"):
        assert OFFERS[key]["stars"] == 3846
    board = stars_board()
    assert "500 $" not in board
    assert "2500" not in board
    assert "5000" not in board
    assert "0.013" not in board
    assert "₽" not in board
    assert "Tribute" not in paradigm()
    assert "3846" in board
    payload = invoice_args("lux_research")
    assert payload["currency"] == "XTR"
    assert payload["prices"][0]["amount"] == 3846
    assert payload["provider_token"] == ""
