from langgraph.graph import StateGraph, END
from typing import TypedDict, Optional

from app.services.lichess_service import get_theoretical_moves
from app.services.stockfish_service import evaluate_position
from app.services.embedding_service import search_similar_chunks


# Structure de l'état partagé entre les différentes étapes du workflow
class AgentState(TypedDict):
    fen: str                    # Position actuelle au format FEN
    moves: list                 # Coups théoriques proposés par Lichess
    evaluation: Optional[dict] # Analyse de la position par Stockfish
    context: list               # Informations contextuelles récupérées dans Milvus
    source: str                 # Source principale utilisée
    theoretical: bool           # Indique si la position appartient à une ouverture connue


# Étape 1 : interrogation de Lichess pour récupérer les coups théoriques
async def node_lichess(state: AgentState) -> AgentState:
    result = await get_theoretical_moves(state["fen"])

    return {
        **state,
        "moves": result.get("moves", []),
        "theoretical": result.get("theoretical", False),
        "source": "lichess"
    }


# Étape 2 : analyse de la position avec Stockfish
def node_stockfish(state: AgentState) -> AgentState:
    """
    Une évaluation moteur est effectuée systématiquement
    afin d'obtenir une analyse objective de la position.
    """
    result = evaluate_position(state["fen"])

    return {
        **state,
        "evaluation": result,
    }


# Étape 3 : recherche de contexte pédagogique dans Milvus
async def node_milvus(state: AgentState) -> AgentState:

    # Si des coups théoriques ont été trouvés,
    # le premier coup est utilisé comme base de recherche
    if state["moves"] and len(state["moves"]) > 0:
        query = state["moves"][0].get("move", "ouverture echecs")

    # Sinon, une requête plus générique est utilisée
    else:
        query = "ouverture echecs position"

    chunks = search_similar_chunks(query, top_k=2)

    return {
        **state,
        "context": chunks
    }


# Construction du workflow LangGraph
def build_chess_agent():
    graph = StateGraph(AgentState)

    # Déclaration des nodes
    graph.add_node("lichess", node_lichess)
    graph.add_node("stockfish", node_stockfish)
    graph.add_node("milvus", node_milvus)

    # Point d'entrée du workflow
    graph.set_entry_point("lichess")

    # Définition de la séquence d'exécution
    graph.add_edge("lichess", "stockfish")
    graph.add_edge("stockfish", "milvus")
    graph.add_edge("milvus", END)

    # Compilation du workflow
    return graph.compile()


# Initialisation de l'agent
chess_agent = build_chess_agent()