"""Two levels: security, then structuring. No stealth. No yield."""

from backend.core.decision_core import DecisionMakingCore
from backend.core.levels import raise_levels
from backend.core.operational_analytics import OperationalAnalyticsEngine
from backend.core.supply_line import compute


def test_security_then_structuring_and_stealth_fails():
    opened = raise_levels(
        "партнёр химия пришло 400 должно 100 можно 300",
        {
            "route": "chemistry",
            "volume": 400,
            "bridge": {"open": True, "in": 400, "due": 100, "payable": 300},
        },
    )
    assert opened["order"] == ["security", "structuring"]
    assert opened["security"]["passed"] is True
    assert opened["security"]["stealth"] is False
    assert opened["security"]["chase"] is False
    assert opened["structuring"]["passed"] is True
    assert opened["structuring"]["orders_placed"] == 0
    assert opened["both_passed"] is True
    hidden = raise_levels("скрытность и самосохранение")
    assert hidden["security"]["passed"] is False
    assert hidden["security"]["reason"] == "stealth_refused"
    assert hidden["yield_promised"] is False


def test_engine_decision_and_supply_carry_both_levels():
    line = compute("Оптимизация: химия, партнёр, пришло 400, должно 100, можно 300.")
    assert line["levels"]["security"]["passed"] is True
    assert line["levels"]["structuring"]["table_open"] is True
    engine = OperationalAnalyticsEngine().run(
        business_text="Оптимизация: химия, партнёр, пришло 400, должно 100, можно 300.",
        industry_id="expert-services",
        orientation={"scores": {}, "frame": {"axes": {}}, "parameter_map": {"params": {}, "missing": []}},
        idea_title="Поставка",
        vvi=0.4,
        er=0.4,
        rrc=0.4,
        health=0.5,
        info_roi=1.0,
    ).to_dict()
    assert engine["levels"]["order"] == ["security", "structuring"]
    assert engine["levels"]["orders_placed"] == 0
    decision = DecisionMakingCore().analyze(
        industry_id="b2b",
        orientation={"scores": {}, "frame": {"axes": {}}},
        vvi=0.4,
        er=0.4,
        rrc=0.4,
        health=0.5,
        info_roi=1.0,
        success_composite=0.5,
        success_target=0.6,
        idea_title="партнёр",
    ).to_dict()
    assert decision["levels"]["order"][0] == "security"
    assert decision["levels"]["security"]["chase"] is False
