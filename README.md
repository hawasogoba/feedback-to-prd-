# Feedback-to-PRD — De la voix utilisateur au brief produit, assisté par IA

## Le problème que ce projet adresse

Dans une équipe Produit, le plus dur n'est pas de manquer de retours utilisateurs — c'est de les transformer en décisions. Entre les avis sur le store, les tickets support et les notes d'interview, l'information est dispersée, répétitive, et il est facile de prioriser "à l'instinct" plutôt qu'à partir de signaux clairs.

Ce projet est un pipeline qui prend des retours utilisateurs bruts et produit, de façon assistée par IA :
1. **Des thèmes produit clairs** à partir de retours dispersés (clustering + sentiment)
2. **Une priorisation objectivée** (framework RICE simplifié)
3. **Un premier brief produit (PRD léger)** prêt à être challengé et affiné par une équipe Produit

L'objectif n'est pas de remplacer le travail de discovery d'un PM, mais de lui faire gagner le temps perdu sur la phase de tri et de premier brouillon, pour se concentrer sur les décisions et les échanges avec les équipes.

## Pourquoi ce projet (lien avec le poste)

Ce projet a été construit en réponse directe aux missions décrites dans l'offre de stage Product Manager :
- *"Talk directly to users... synthesize data into sharp product insights"* → étape de clustering thématique
- *"Draft comprehensive PRDs, feature briefs, and clear acceptance criteria"* → étape de génération de brief
- *"You spend time testing the latest AI developments"* → l'ensemble du pipeline est construit autour de l'IA comme outil de travail, pas comme gadget

## Architecture

```
data/user_feedback_sample.csv   → 20 retours utilisateurs synthétiques (produit fictif : miroir connecté)
        │
        ▼
src/cluster_themes.py           → regroupe les retours en thèmes + sentiment
        │
        ▼
src/prioritize.py               → Scoring RICE simplifié (Reach × Impact × Confidence / Effort)
        │
        ▼
src/generate_prd.py             → rédige un brief produit pour le thème prioritaire
        │
        ▼
outputs/PRD_*.md                → Brief produit prêt à être partagé (ex. dans Confluence)
```

Le pipeline est orchestré avec **LangGraph** (3 nœuds : cluster → prioritize → generate_prd), ce qui permet de visualiser et de faire évoluer facilement chaque étape indépendamment.

## Lancer le projet

```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY="votre_clé"
python main.py
```

Les résultats pré-générés sont déjà disponibles dans `outputs/` pour consultation sans avoir besoin d'exécuter le pipeline (clé API non requise pour les consulter).

## Exemple de résultat obtenu

Sur le jeu de données d'exemple (20 retours utilisateurs sur un produit fictif type "miroir connecté"), le pipeline a identifié 4 thèmes, et a priorisé **"Connectivité Wi-Fi instable"** comme sujet le plus urgent (score RICE le plus élevé, sentiment négatif dominant, touchant particulièrement les power users) plutôt que la demande de fonctionnalité la plus visible ("rappels santé personnalisés").

→ Voir [`outputs/themes_prioritized.json`](outputs/themes_prioritized.json) et [`outputs/PRD_Connectivite_WiFi_instable.md`]([outputs/PRD_Connectivité_Wi-Fi_instable.md](https://github.com/hawasogoba/feedback-to-prd-/blob/main/outputs/PRD_Connectivite_WiFi_instable.md))

C'est précisément le type d'arbitrage qu'un PM doit savoir faire : préférer corriger une douleur silencieuse mais fréquente plutôt que de céder à la demande de fonctionnalité la plus exprimée.

## Limites et prochaines étapes

- Le scoring RICE utilise un "Effort" fixé manuellement pour la démo — en conditions réelles, il faudrait le co-définir avec l'équipe technique.
- Le clustering est actuellement mono-passe ; sur un vrai volume de feedback, on ajouterait une étape de déduplication et un seuil de confiance avant priorisation.
- Le brief généré est un point de départ, pas un livrable final : il est pensé pour être challengé en revue produit, pas pour remplacer la discussion d'équipe.

## Stack
Python · Anthropic API (Claude) · LangGraph · pandas
