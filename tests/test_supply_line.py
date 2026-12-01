"""The operational engine carries the supply line. No yield, no order."""

from backend.core.supply_line import compute
from backend.core.request_pipeline import process_client_request


def test_devices_open_only_with_a_named_party_and_no_promise():
    out = compute(
        "Оптимизация продукта: химия и преобразователь, партнёр, объём 400, срок в понедельник. "
        "Пришло 400, должно 100, можно 300. Коэффициент 400 0.5."
    )
    assert out["practice"]["practice"] == "product_optimization"
    assert out["practice"]["opens"] == "devices"
    assert "chemistry" in out["devices"]
    assert "converter" in out["devices"]
    assert out["bridge"]["open"] is True
    assert out["bridge"]["payable"] == 300
    assert out["sla"] == "named"
    assert out["risk"] == "named"
    assert out["opened"] is True
    assert out["models"][0]["id"] == "conversion"
    assert out["models"][0]["invented"] is False
    assert out["yield_promised"] is False
    assert out["prosperity_promised"] is False
    assert out["orders_placed"] == 0
    assert out["eval_floor"] == 0.72
    assert out["sides"]["ranked"] is False


def test_wait_and_handshake_stay_shut_and_sides_come_from_the_post():
    waited = compute("Подождём биткоин полгода и потом рыба")
    assert waited["opened"] is False
    assert waited["reason"] == "wait_is_not_a_supply"
    quiet = compute("Поставка на доверии")
    assert quiet["reason"] == "handshake_is_not_a_table"
    post = compute("B2B client network, capital for assets, 18 year olds")
    assert post["sides"]["found"] == ["youth", "capital_for_assets", "b2b"]
    assert post["prosperity_promised"] is False


def test_pipeline_attaches_the_line():
    out = process_client_request(
        {
            "industry": "expert-services",
            "business": "B2B поставка, партнёр, химия, объём 12, срок понедельник.",
            "track": "all",
            "lang": "ru",
        }
    )
    line = out["supply_line"]
    assert line["practice"]["opens"] == "devices"
    assert line["orders_placed"] == 0
    assert line["yield_promised"] is False
    assert "operational_analytics" in out
