from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse
from app.agent.chess_agent import chess_agent

router = APIRouter(prefix="/api/v1", tags=["Chess"])

@router.get("/moves/{fen:path}")
async def get_moves(fen: str):
    fen = fen.replace('_', ' ')
    if not fen or len(fen.strip()) == 0:
        raise HTTPException(status_code=400, detail="FEN manquant")

    try:
        result = await chess_agent.ainvoke({
            "fen": fen,
            "moves": [],
            "evaluation": None,
            "context": [], 
            "source": "",
            "theoretical": False
        })

        return JSONResponse(
            content={
                "fen": fen,
                "source": result["source"],
                "theoretical": result["theoretical"],
                "moves": result["moves"],
                "stockfish_fallback": result["evaluation"]
            },
            media_type="application/json; charset=utf-8"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/evaluate/{fen:path}")
async def evaluate(fen: str):
    fen = fen.replace('_', ' ')
    if not fen or len(fen.strip()) == 0:
        raise HTTPException(status_code=400, detail="FEN manquant")

    try:
        result = await chess_agent.ainvoke({
            "fen": fen,
            "moves": [],
            "evaluation": None,
            "context": [],
            "source": "",
            "theoretical": False
        })

        if not result["evaluation"]:
            raise HTTPException(status_code=400, detail="Impossible d'évaluer la position")

        return JSONResponse(
            content=result["evaluation"],
            media_type="application/json; charset=utf-8"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))