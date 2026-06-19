"""
Étape 1 — Clustering thématique des retours utilisateurs.

Prend un CSV de feedback brut et utilise Claude pour regrouper les retours
en thèmes produit, avec fréquence et tonalité (sentiment) par thème.
"""
import json
import os
import pandas as pd
from anthropic import Anthropic

MODEL = "claude-sonnet-4-6"

CLUSTER_PROMPT = """Tu es un Product Analyst. Voici une liste de retours utilisateurs bruts
pour un produit connecté (miroir intelligent avec écran et widgets).

Ta tâche : regrouper ces retours en 3 à 5 thèmes produit distincts.
Pour chaque thème, fournis :
- "theme": un nom court et clair
- "summary": une synthèse en une phrase de ce que disent les utilisateurs
- "feedback_ids": la liste des ids de feedback qui appartiennent à ce thème
- "sentiment": "positif", "négatif" ou "mixte"

Réponds UNIQUEMENT avec un JSON valide, sous la forme d'une liste d'objets.
Pas de texte avant ou après le JSON.

Retours utilisateurs :
{feedback_block}
"""


def load_feedback(csv_path: str) -> pd.DataFrame:
    return pd.read_csv(csv_path)


def format_feedback_block(df: pd.DataFrame) -> str:
    lines = [f"[id={row.id}] ({row.user_segment}) {row.feedback_text}" for _, row in df.iterrows()]
    return "\n".join(lines)


def cluster_themes(df: pd.DataFrame) -> list[dict]:
    client = Anthropic()  # nécessite ANTHROPIC_API_KEY dans l'environnement
    feedback_block = format_feedback_block(df)
    prompt = CLUSTER_PROMPT.format(feedback_block=feedback_block)

    response = client.messages.create(
        model=MODEL,
        max_tokens=2000,
        messages=[{"role": "user", "content": prompt}],
    )
    text = response.content[0].text.strip()
    # Sécurité si le modèle entoure le JSON de balises markdown malgré l'instruction
    text = text.replace("```json", "").replace("```", "").strip()
    return json.loads(text)


def attach_frequency(themes: list[dict], df: pd.DataFrame) -> list[dict]:
    for theme in themes:
        theme["frequency"] = len(theme.get("feedback_ids", []))
        ids = set(theme.get("feedback_ids", []))
        segment_counts = df[df["id"].isin(ids)]["user_segment"].value_counts().to_dict()
        theme["power_user_count"] = segment_counts.get("power_user", 0)
    return themes


if __name__ == "__main__":
    df = load_feedback("data/user_feedback_sample.csv")
    themes = cluster_themes(df)
    themes = attach_frequency(themes, df)

    os.makedirs("outputs", exist_ok=True)
    with open("outputs/themes.json", "w", encoding="utf-8") as f:
        json.dump(themes, f, ensure_ascii=False, indent=2)

    print(f"{len(themes)} thèmes identifiés → outputs/themes.json")
