"""
Étape 2 — Priorisation des thèmes avec un framework type RICE simplifié.

Score = (Reach * Impact * Confidence) / Effort

- Reach       : fréquence du thème (nb de retours concernés), normalisée /10
- Impact      : 3 si sentiment négatif (douleur forte), 2 si mixte, 1 si positif
- Confidence  : plus élevée si le thème est aussi remonté par des power users
- Effort      : estimation manuelle (1 = facile, 5 = complexe) — à ajuster par un PM,
                ici fixée à une valeur par défaut pour la démo
"""
import json

IMPACT_MAP = {"négatif": 3, "mixte": 2, "positif": 1}

# Effort estimé manuellement par thème (à adapter selon contexte réel produit)
DEFAULT_EFFORT = 2
EFFORT_OVERRIDES = {
    "Connectivité Wi-Fi instable": 3,  # touche au firmware/réseau, plus complexe
}


def score_theme(theme: dict) -> float:
    reach = theme["frequency"] / 10
    impact = IMPACT_MAP.get(theme.get("sentiment", "mixte"), 2)
    confidence = 1.0 + (0.1 * theme.get("power_user_count", 0))
    effort = EFFORT_OVERRIDES.get(theme["theme"], DEFAULT_EFFORT)
    return round((reach * impact * confidence) / effort, 2)


def prioritize(themes: list[dict]) -> list[dict]:
    for theme in themes:
        theme["rice_score"] = score_theme(theme)
    return sorted(themes, key=lambda t: t["rice_score"], reverse=True)


if __name__ == "__main__":
    with open("outputs/themes.json", encoding="utf-8") as f:
        themes = json.load(f)

    ranked = prioritize(themes)

    with open("outputs/themes_prioritized.json", "w", encoding="utf-8") as f:
        json.dump(ranked, f, ensure_ascii=False, indent=2)

    print("Priorisation terminée :")
    for t in ranked:
        print(f"  - {t['theme']}: score={t['rice_score']} (freq={t['frequency']}, sentiment={t['sentiment']})")
