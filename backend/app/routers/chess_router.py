from fastapi import APIRouter, HTTPException
from app.services.lichess_service import get_theoretical_moves
from app.services.stockfish_service import evaluate_position

router = APIRouter(prefix="/api/v1", tags=["Chess"])


@router.get("/moves/{fen:path}")
async def get_moves(fen: str):
    """
    Retourne les coups théoriques pour une position FEN.
    Si aucun coup théorique n'est trouvé, appelle Stockfish.
    """
    if not fen or len(fen.strip()) == 0:
        raise HTTPException(status_code=400, detail="FEN manquant")

    # On interroge Lichess en premier
    result = await get_theoretical_moves(fen)

    # Si position hors théorie → on bascule sur Stockfish
    if not result["theoretical"]:
        stockfish_result = evaluate_position(fen)
        result["stockfish_fallback"] = stockfish_result

    return result


@router.get("/evaluate/{fen:path}")
async def evaluate(fen: str):
    """
    Retourne l'évaluation Stockfish d'une position FEN.
    """
    if not fen or len(fen.strip()) == 0:
        raise HTTPException(status_code=400, detail="FEN manquant")

    result = evaluate_position(fen)

    if not result["valid"]:
        raise HTTPException(
            status_code=400,
            detail=result.get("error", "Position FEN invalide")
        )

    return result