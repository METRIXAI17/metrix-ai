"""Lightweight scientific agents for Metrix AI engine.

No heavy model weights. No external LLM calls by default.
Local knowledge cards + simple agentic loops for:
- Chemistry (formulations, reactions, safety bounds)
- Energy (converters, efficiency, SMR/geo/solar sketches)
- Converters as equipment (transformers, inverters, physical security)
- Math models (optimization, forecasts, ideal forms)
- Data processing / regeneration / neuro-root related (non-medical)

Dominant for scientific data ingestion and harness concepts.
Keeps footprint tiny. Integrates with pure_vehicle terminal and robotics_harness.
"""

from __future__ import annotations

import json
import time
from typing import Any

# Local cards — no network, no weights
SCIENCE_CARDS: dict[str, dict[str, Any]] = {
    "chemistry": {
        "domain": "chemistry",
        "asks": "Named compounds, ratios, conditions, safety bounds. No ungrounded synthesis.",
        "refuses": "Unnamed reaction or yield claim without measured data.",
        "examples": ["supplement formulation", "wine chemistry", "fish preservation", "confectionery"],
        "outputs": ["formulation_card", "safety_bounds", "equipment_list"],
    },
    "energy": {
        "domain": "energy",
        "asks": "Source, converter type, efficiency number, autonomy duration.",
        "refuses": "Infinite energy or unmeasured conversion claim.",
        "examples": ["SMR sketch", "geothermal", "solar+storage", "diesel backup"],
        "outputs": ["energy_balance", "converter_spec", "autonomy_hours"],
    },
    "converters": {
        "domain": "converters",
        "asks": "Input/output form, efficiency, physical security method.",
        "refuses": "Black-box converter without named interface.",
        "examples": ["transformer", "inverter", "data-to-action", "memory-to-state"],
        "outputs": ["interface_card", "security_method", "state_preservation"],
    },
    "math_models": {
        "domain": "math_models",
        "asks": "Named variables, objective, constraints, data source.",
        "refuses": "Model without measurable inputs or ideal-form difference.",
        "examples": ["volume optimization", "cash bridge", "acceptance forecast", "ideal form delta"],
        "outputs": ["model_card", "ideal_form", "optimization_suggestion"],
    },
    "data_processing": {
        "domain": "data_processing",
        "asks": "Raw signal, source name, processing step, output form.",
        "refuses": "Anonymous stream or hidden state.",
        "examples": ["sensor telemetry", "cash table sync", "partner obligation", "regeneration log"],
        "outputs": ["processed_card", "state_snapshot", "discrepancy"],
    },
}

READERS = tuple(SCIENCE_CARDS.keys())


def _text(value: Any, limit: int = 800) -> str:
    return str(value or "").strip()[:limit]


def read_scientific(reader: str, note: str, context: dict[str, Any] | None = None) -> dict[str, Any]:
    name = _text(reader, 40).lower()
    body = _text(note)
    if name not in SCIENCE_CARDS:
        return {"ok": False, "reason": "unknown_scientific_reader", "available": list(READERS)}
    if len(body) < 12:
        return {"ok": False, "reason": "note_short", "reader": name}
    card = SCIENCE_CARDS[name]
    # Simple agentic step: extract named elements
    named = [w for w in body.split() if w[:1].isupper() or any(c.isdigit() for c in w)][:8]
    return {
        "ok": True,
        "reader": name,
        "domain": card["domain"],
        "asks": card["asks"],
        "holds": body,
        "refuses": card["refuses"],
        "named_elements": named,
        "suggested_outputs": card["outputs"],
        "weights_loaded": False,
        "external_llm": False,
        "self_preservation": False,
        "orders_placed": 0,
        "yield_promised": False,
        "context_keys": list((context or {}).keys())[:5],
    }


def scientific_harness(payload: dict[str, Any] | None) -> dict[str, Any]:
    """Run scientific agents on notes. Returns structured cards only."""
    data = payload or {}
    notes = data.get("notes") if isinstance(data.get("notes"), list) else []
    cards = []
    for row in notes:
        if not isinstance(row, dict):
            continue
        cards.append(
            read_scientific(
                _text(row.get("reader")),
                _text(row.get("note")),
                row.get("context") if isinstance(row.get("context"), dict) else None,
            )
        )
    return {
        "ok": True,
        "readers": list(READERS),
        "cards": cards,
        "bytes_hint": "scientific_cards_only",
        "model_weights": False,
        "agentic_loops": len(cards),
        "resource_footprint": "tiny",
    }


class ScientificAgent:
    """Minimal agent for one scientific domain. State machine, no chat."""

    def __init__(self, domain: str):
        if domain not in SCIENCE_CARDS:
            raise ValueError(f"unknown domain {domain}")
        self.domain = domain
        self.card = SCIENCE_CARDS[domain]
        self.steps: list[dict[str, Any]] = []

    def step(self, note: str, prior: dict[str, Any] | None = None) -> dict[str, Any]:
        result = read_scientific(self.domain, note, prior)
        self.steps.append({"ts": time.time(), "note": note[:120], "result": result})
        return result

    def synthesize(self) -> dict[str, Any]:
        """Combine steps into one ideal-form card."""
        if not self.steps:
            return {"ok": False, "reason": "no_steps"}
        last = self.steps[-1]["result"]
        return {
            "ok": True,
            "domain": self.domain,
            "ideal_form": {
                "asks": self.card["asks"],
                "refuses": self.card["refuses"],
                "accumulated_named": list(
                    {e for s in self.steps for e in (s["result"].get("named_elements") or [])}
                )[:12],
                "suggested_outputs": self.card["outputs"],
            },
            "steps_count": len(self.steps),
            "last_holds": last.get("holds"),
            "yield_promised": False,
        }


def run_scientific_pipeline(
    domain: str,
    notes: list[str],
    *,
    context: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Full agentic run for one domain. Lightweight."""
    try:
        agent = ScientificAgent(domain)
    except ValueError as exc:
        return {"ok": False, "error": str(exc)}
    for n in notes:
        agent.step(n, context)
    synth = agent.synthesize()
    return {
        "ok": True,
        "pipeline": "scientific",
        "domain": domain,
        "synthesis": synth,
        "raw_steps": len(agent.steps),
        "resource": "local_cards_only",
    }


# Equipment / converter helpers
def converter_spec(name: str, input_form: str, output_form: str, efficiency: float | None = None) -> dict[str, Any]:
    return {
        "name": _text(name, 80),
        "input": _text(input_form, 120),
        "output": _text(output_form, 120),
        "efficiency": efficiency,
        "physical_security": "named_interface_only",
        "stealth": False,
        "orders": 0,
    }


def energy_balance(sources: list[dict[str, Any]]) -> dict[str, Any]:
    total = 0.0
    for s in sources:
        try:
            total += float(s.get("kw") or 0)
        except (TypeError, ValueError):
            pass
    return {
        "sources_count": len(sources),
        "total_kw": round(total, 2),
        "autonomy_hint": "requires_named_storage",
        "yield_promised": False,
    }


def math_model_card(
    objective: str,
    variables: list[str],
    constraints: list[str],
    data_source: str,
) -> dict[str, Any]:
    return {
        "objective": _text(objective),
        "variables": variables[:10],
        "constraints": constraints[:10],
        "data_source": _text(data_source, 200),
        "ideal_form_delta": "to_be_measured",
        "optimization": "local_suggestion_only",
    }


# Integration point for terminal / contours
def scientific_terminal_hook(situation: dict[str, Any]) -> dict[str, Any]:
    """Hook for pure_vehicle terminal when scientific domain detected."""
    text = _text(situation.get("text") or situation.get("brief") or "")
    low = text.lower()
    domain = None
    for d in READERS:
        if d in low or any(ex in low for ex in SCIENCE_CARDS[d]["examples"]):
            domain = d
            break
    if not domain:
        return {"ok": False, "hooked": False}
    notes = [text]
    result = run_scientific_pipeline(domain, notes, context=situation)
    return {
        "ok": True,
        "hooked": True,
        "domain": domain,
        "scientific": result,
        "new_product": False,
        "chat": False,
    }
