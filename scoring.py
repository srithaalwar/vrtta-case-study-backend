from math import isfinite

def compute_score(gwp: float, circularity: float, cost: float,
                  weight_gwp: float = 0.4, weight_circ: float = 0.4, weight_cost: float = 0.2,
                  cost_cap: float = 100.0):
    gwp = float(gwp or 0.0)
    circularity = float(circularity or 0.0)
    cost = float(cost or 0.0)

    # GWP score (lower is better)
    gwp_score = 100.0 - (gwp * 10.0)
    gwp_score = max(0.0, min(100.0, gwp_score))

    # Circularity score
    circ_score = max(0.0, min(100.0, circularity))

    # Cost score (lower is better, capped)
    cost_score = 100.0 - (min(cost, cost_cap) / cost_cap * 100.0)
    cost_score = max(0.0, min(100.0, cost_score))

    total_weight = weight_gwp + weight_circ + weight_cost
    score = (gwp_score * weight_gwp + circ_score * weight_circ + cost_score * weight_cost) / total_weight
    return round(score, 2)

def assign_rating(score: float):
    if score >= 85: return "A"
    if score >= 70: return "B"
    if score >= 50: return "C"
    return "D"

def generate_suggestions(data: dict):
    suggestions = []
    materials = [m.lower() for m in (data.get("materials") or [])]

    if any("plastic" in m for m in materials):
        suggestions.append("Reduce or replace plastic materials.")
    if (data.get("transport") or "").lower() == "air":
        suggestions.append("Avoid air transport; use sea/rail instead.")
    if (data.get("packaging") or "").lower() not in ("recyclable", "biodegradable", "compostable"):
        suggestions.append("Use recyclable or biodegradable packaging.")
    if float(data.get("circularity") or 0) < 50:
        suggestions.append("Improve product circularity.")
    if float(data.get("gwp") or 0) > 5:
        suggestions.append("Reduce product GWP.")

    return list(dict.fromkeys(suggestions))  # dedupe
