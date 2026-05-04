from langgraph.graph import StateGraph, END
from typing import TypedDict, Optional
from app.services.lichess_service import get_theoretical_moves
from app.services.stockfish_service import evaluate_position
from app.services.embedding_service import search_similar_chunks

class AgentState(TypedDict):
    fen: str
    moves: list
    evaluation: Optional[dict]
    context: list
    source: str
    theoretical: bool

async def node_lichess(state: AgentState) -> AgentState:
    result = await get_theoretical_moves(state["fen"])
    return {
        **state,
        "moves": result.get("moves", []),
        "theoretical": result.get("theoretical", False),
        "source": "lichess"
    }

def node_stockfish(state: AgentState) -> AgentState:
    """Toujours évaluer avec Stockfish"""
    result = evaluate_position(state["fen"])
    return {
        **state,
        "evaluation": result,
    }

async def node_milvus(state: AgentState) -> AgentState:
    if state["moves"] and len(state["moves"]) > 0:
        query = state["moves"][0].get("move", "ouverture echecs")
    else:
        query = "ouverture echecs position"
    chunks = search_similar_chunks(query, top_k=2)
    return {
        **state,
        "context": chunks
    }

def build_chess_agent():
    graph = StateGraph(AgentState)

    graph.add_node("lichess", node_lichess)
    graph.add_node("stockfish", node_stockfish)
    graph.add_node("milvus", node_milvus)

    graph.set_entry_point("lichess")

    # Toujours passer par Stockfish après Lichess
    graph.add_edge("lichess", "stockfish")
    graph.add_edge("stockfish", "milvus")
    graph.add_edge("milvus", END)

    return graph.compile()

chess_agent = build_chess_agent()