"""Rubles are gone from the public board. Stars invoices do not use Tribute."""

from telegram_app.catalog import OFFERS, invoice_args, paradigm, stars_board, stars_from_usd


def test_luxury_and_mass_are_stars_and_the_invoice_is_direct():
    assert stars_from_usd(500) == 38462
    assert OFFERS["lux_research"]["stars"] == 38462
    assert OFFERS["lux_process"]["stars"] == 38462
    assert OFFERS["lux_sales"]["stars"] == 38462
    board = stars_board()
    assert "500 $" not in board
    assert "2500" not in board
    assert "5000" not in board
    assert OFFERS["files"]["stars"] == 3846
    assert OFFERS["private"]["stars"] == 3846
    assert OFFERS["dev"]["stars"] == 3846
    assert "0.013" not in stars_board()
    assert "₽" not in stars_board()
    assert "Tribute" not in paradigm()
    payload = invoice_args("lux_research")
    assert payload["currency"] == "XTR"
    assert payload["prices"][0]["amount"] == 38462
    assert payload["provider_token"] == ""
