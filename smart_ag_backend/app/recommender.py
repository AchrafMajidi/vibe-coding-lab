"""Phase 4 rule-based recommender (modular, extendable).

Rules implemented:
- Irrigation: trigger when soil moisture < 40%. If temperature > 35°C, note increased evaporation.
- Fertilization: suggest fertilizers when nutrients (N, P, K) are below thresholds.

Each rule function returns zero or more recommendation dicts with `action`, `reason`, and `priority`.
"""

from typing import List, Dict, Optional

# Thresholds (easy to adjust or move to config)
SM_THRESHOLD = 40.0  # soil moisture percent threshold for irrigation
HIGH_TEMP_EVAP = 35.0  # temperature above which evaporation increases
N_THRESHOLD = 50.0  # nitrogen ppm
P_THRESHOLD = 30.0  # phosphorus ppm
K_THRESHOLD = 60.0  # potassium ppm


def _format_val(v: Optional[float]) -> str:
    return f"{v:.1f}" if isinstance(v, (int, float)) else "N/A"


def irrigation_rule(record) -> List[Dict]:
    """Irrigation rule:

    - Apply when soil moisture is below `SM_THRESHOLD`.
    - If temperature is high (> `HIGH_TEMP_EVAP`) include that in the reason because
      hotter conditions increase evapotranspiration and therefore irrigation need.
    """
    recs: List[Dict] = []
    sm = record.soil_moisture
    t = record.temperature

    if sm is None:
        return recs

    if sm < SM_THRESHOLD:
        reason_parts = [f"Soil moisture { _format_val(sm) }% below threshold {SM_THRESHOLD}%"]
        if t is not None and t > HIGH_TEMP_EVAP:
            reason_parts.append(f"temperature { _format_val(t) }°C increases evaporation")

        reason = ", ".join(reason_parts)
        recs.append({
            "action": "Irrigate crops",
            "reason": reason,
            "priority": "high",
        })

    return recs


def fertilization_rule(record) -> List[Dict]:
    """Fertilization rule:

    - Suggest nutrient-specific fertilizer when measured concentration is below thresholds.
    - Each nutrient is checked independently so multiple recommendations can be returned.
    """
    recs: List[Dict] = []
    n = record.nitrogen
    p = record.phosphorus
    k = record.potassium

    if n is not None and n < N_THRESHOLD:
        recs.append({
            "action": "Apply nitrogen fertilizer",
            "reason": f"Nitrogen { _format_val(n) } ppm below threshold {N_THRESHOLD} ppm",
            "priority": "medium",
        })

    if p is not None and p < P_THRESHOLD:
        recs.append({
            "action": "Apply phosphorus fertilizer",
            "reason": f"Phosphorus { _format_val(p) } ppm below threshold {P_THRESHOLD} ppm",
            "priority": "medium",
        })

    if k is not None and k < K_THRESHOLD:
        recs.append({
            "action": "Apply potassium fertilizer",
            "reason": f"Potassium { _format_val(k) } ppm below threshold {K_THRESHOLD} ppm",
            "priority": "medium",
        })

    return recs


def generate_recommendations(record) -> List[Dict]:
    """Run all rule modules and collect recommendations.

    The structure keeps rule checks modular to make future extension straightforward.
    """
    recommendations: List[Dict] = []

    # Run irrigation rules
    recommendations.extend(irrigation_rule(record))

    # Run fertilization rules
    recommendations.extend(fertilization_rule(record))

    # Placeholder: additional rules (pH, pest risk, shading, etc.) can be appended here

    if not recommendations:
        # Default recommendation when everything is within thresholds
        recommendations.append({
            "action": "No action needed",
            "reason": "All monitored metrics are within configured thresholds",
            "priority": "low",
        })

    return recommendations
