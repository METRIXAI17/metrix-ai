"""Volume Life Transformer

3 секунды, которые стоили 10 лет → 3 секунды = 10 лет полного объёма жизни Макса из Питера.
Живи в СВОЁМ объёме.
"""

from typing import Dict, Any
import json

class VolumeTransformer:
    def __init__(self, profile: Dict[str, Any] = None):
        self.profile = profile or self._default_max_spb()
    
    def _default_max_spb(self) -> Dict[str, Any]:
        return {
            "name": "Max from St. Petersburg",
            "volume_unit": "full_personal_life_years",
            "baseline_cost": {"seconds": 3, "years_lost": 10},
            "target": {"seconds": 3, "years_gained": 10},
            "city": "Saint Petersburg",
            "principle": "live everything in OWN volume"
        }
    
    def transform_moment(self, moment_description: str, decision: str) -> Dict[str, Any]:
        """
        Превращает 3-секундный момент решения в 10 лет полного объёма.
        """
        # Детерминированная логика без LLM — в стиле ядра Metrix
        volume_multiplier = 10 / 3  # years per second in target state
        
        result = {
            "input_moment": moment_description,
            "decision": decision,
            "transformation": {
                "from": f"3 seconds costing {self.profile['baseline_cost']['years_lost']} years",
                "to": f"3 seconds generating {self.profile['target']['years_gained']} years of {self.profile['name']}'s full volume",
                "principle": self.profile["principle"]
            },
            "expanded_volume": {
                "years": 10,
                "lived_in": "OWN volume",
                "city_context": self.profile["city"],
                "compounding": "micro-decision → life trajectory alignment"
            },
            "next_action": "Execute the decision in full personal volume. No external chat. Own contour."
        }
        return result
    
    def to_telegram_message(self, transform_result: Dict[str, Any]) -> str:
        t = transform_result["transformation"]
        e = transform_result["expanded_volume"]
        return (
            f"⏱️ 3 секунды → {e['years']} лет
"
            f"Было: {t['from']}
"
            f"Стало: {t['to']}
"
            f"Принцип: {t['principle']}
"
            f"Живи в СВОЁМ объёме. {e['city_context']}."
        )

if __name__ == "__main__":
    vt = VolumeTransformer()
    example = vt.transform_moment(
        "Критический момент решения",
        "Выбрать свой объём"
    )
    print(json.dumps(example, ensure_ascii=False, indent=2))
    print(vt.to_telegram_message(example))
