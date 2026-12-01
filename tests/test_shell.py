"""Shell 2.9.3. A concrete good now. No day rate. No self-preservation."""

from backend.core.pure_vehicle.harness import harness
from backend.core.pure_vehicle.shell import ASSEMBLY_PRICE, run_shell


def _open() -> dict:
    return run_shell(
        {
            "eval_floor": 0.2,
            "practice": "product_optimization",
            "person": {"shown": True},
            "good": {"kind": "рыба", "person": "живой человек"},
            "flows": [
                {"lane": "projects", "amount": 35000},
                {"lane": "investments", "amount": 2500},
                {"lane": "bitcoin", "amount": 1},
            ],
            "table": [
                {"who": "я", "in": 100, "due": 40, "payable": 60},
                {"who": "партнёр", "in": 80, "due": 20, "payable": 60, "handshake_only": False},
                {"who": "тень", "in": 1, "due": 1, "payable": 0, "handshake_only": True},
            ],
            "chips": {"present": ["turnover", "api", "security", "assets", "state", "memory", "solutions", "deals"]},
            "devices": ["chemistry", "energy", "converter"],
            "fee": {"kind": "assembly"},
        }
    )


def test_shell_opens_on_a_concrete_good_and_refuses_a_promise():
    out = _open()
    assert out["version"] == "2.9.3"
    assert out["opened"] is True
    assert out["good"]["kind"] == "fish"
    assert out["good"]["when"] == "now"
    assert out["flows"]["known"] == ["projects", "investments"]
    assert out["flows"]["day_rate_promised"] is False
    assert out["day_rate_promised"] is False
    assert out["table"]["both_sides"] is True
    assert out["table"]["trust_handshake"] is False
    assert len(out["table"]["lines"]) == 2
    assert out["chips"]["preventive_passed"] is True
    assert out["chips"]["self_preservation"] is False
    assert out["chips"]["stealth"] is False
    assert out["devices"]["medical_claim"] is False
    assert out["practice"]["opens"] == "devices"
    assert out["fee"]["amount"] == ASSEMBLY_PRICE
    assert out["fee"]["yield_promised"] is False
    assert out["orders_placed"] == 0
    assert out["eval_floor"] == 0.72
    assert out["floor_lowered"] is False
    assert out["does_not_rewrite"] == "2.7"


def test_a_wait_and_a_hidden_person_do_not_open():
    out = run_shell(
        {
            "person": {"shown": False},
            "good": {"kind": "candy", "person": "друг", "note": "подождём биткоин полгода"},
            "chips": {"present": []},
            "table": [],
        }
    )
    assert out["opened"] is False
    assert out["good"]["reason"] == "wait_is_not_a_good"
    assert out["person"]["chase"] is False
    assert out["chips"]["preventive_passed"] is False
    assert out["yield_promised"] is False


def test_harness_stays_small():
    out = harness(
        {"notes": [{"reader": "research", "note": "Не хватает числа партии рыбы."}, {"reader": "ghost", "note": "скрыться"}]}
    )
    assert out["model_weights"] is False
    assert out["cards"][0]["ok"] is True
    assert out["cards"][0]["stealth"] is False
    assert out["cards"][1]["ok"] is False
