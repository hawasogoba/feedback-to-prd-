"""
Pipeline complet : Feedback brut -> Thèmes -> Priorisation -> PRD.

Orchestré avec LangGraph pour garder une trace claire de chaque étape
(cohérent avec l'usage d'agents IA déjà pratiqué sur d'autres projets).
"""
import json
import os
from typing import TypedDict

from langgraph.graph import StateGraph, END

from src.cluster_themes import load_feedback, cluster_themes, attach_frequency
from src.prioritize import prioritize
from src.generate_prd import generate_prd


class PipelineState(TypedDict):
    csv_path: str
    themes: list
    ranked_themes: list
    prd_text: str
    prd_path: str


def node_cluster(state: PipelineState) -> PipelineState:
    df = load_feedback(state["csv_path"])
    themes = cluster_themes(df)
    themes = attach_frequency(themes, df)
    state["themes"] = themes
    return state


def node_prioritize(state: PipelineState) -> PipelineState:
    state["ranked_themes"] = prioritize(state["themes"])
    return state


def node_generate_prd(state: PipelineState) -> PipelineState:
    top_theme = state["ranked_themes"][0]
    prd_text = generate_prd(top_theme)
    filename = f"outputs/PRD_{top_theme['theme'].replace(' ', '_')}.md"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"# Feature Brief — {top_theme['theme']}\n\n")
        f.write(prd_text)
    state["prd_text"] = prd_text
    state["prd_path"] = filename
    return state


def build_graph():
    graph = StateGraph(PipelineState)
    graph.add_node("cluster", node_cluster)
    graph.add_node("prioritize", node_prioritize)
    graph.add_node("generate_prd", node_generate_prd)

    graph.set_entry_point("cluster")
    graph.add_edge("cluster", "prioritize")
    graph.add_edge("prioritize", "generate_prd")
    graph.add_edge("generate_prd", END)

    return graph.compile()


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    pipeline = build_graph()
    result = pipeline.invoke({"csv_path": "data/user_feedback_sample.csv"})

    with open("outputs/themes_prioritized.json", "w", encoding="utf-8") as f:
        json.dump(result["ranked_themes"], f, ensure_ascii=False, indent=2)

    print("Pipeline terminé.")
    print(f"Thème prioritaire : {result['ranked_themes'][0]['theme']}")
    print(f"PRD généré : {result['prd_path']}")
