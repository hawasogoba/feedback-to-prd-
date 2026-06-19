"""
Étape 3 — Génération automatique d'un brief produit (PRD léger) pour le thème
le mieux priorisé, à partir de la synthèse des retours utilisateurs.
"""
import json
import os
from anthropic import Anthropic

MODEL = "claude-sonnet-4-6"

PRD_PROMPT = """Tu es un Product Manager. Rédige un feature brief (PRD léger) à partir
de ce thème issu de retours utilisateurs.

Thème : {theme}
Synthèse des retours : {summary}
Sentiment dominant : {sentiment}
Nombre de retours concernés : {frequency}
Score de priorisation (RICE) : {rice_score}

Structure attendue, en français, en Markdown :
## Problème utilisateur
## Pourquoi maintenant (preuves issues des retours)
## Proposition de solution (2-3 pistes, pas une seule, avec trade-offs)
## Critères d'acceptation (3 à 5 critères testables)
## Risques / Questions ouvertes

Reste concis et actionnable, comme un vrai brief qu'on pourrait poser dans Confluence.
"""


def generate_prd(theme: dict) -> str:
    client = Anthropic()
    prompt = PRD_PROMPT.format(
        theme=theme["theme"],
        summary=theme["summary"],
        sentiment=theme["sentiment"],
        frequency=theme["frequency"],
        rice_score=theme["rice_score"],
    )
    response = client.messages.create(
        model=MODEL,
        max_tokens=1200,
        messages=[{"role": "user", "content": prompt}],
    )
    return response.content[0].text.strip()


if __name__ == "__main__":
    with open("outputs/themes_prioritized.json", encoding="utf-8") as f:
        ranked = json.load(f)

    top_theme = ranked[0]
    prd_text = generate_prd(top_theme)

    filename = f"outputs/PRD_{top_theme['theme'].replace(' ', '_')}.md"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"# Feature Brief — {top_theme['theme']}\n\n")
        f.write(prd_text)

    print(f"PRD généré pour le thème prioritaire : {top_theme['theme']} → {filename}")
