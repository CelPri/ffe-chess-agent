from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse
from app.services.youtube_service import search_chess_videos

router = APIRouter(prefix="/api/v1", tags=["Videos"])


@router.get("/videos/{opening}")
async def get_videos(opening: str, max_results: int = 3):
    """
    Retourne des vidéos YouTube pour une ouverture donnée.
    Exemple : /videos/Sicilienne
    """
    if not opening or len(opening.strip()) == 0:
        raise HTTPException(status_code=400, detail="Nom d'ouverture manquant")

    result = await search_chess_videos(opening, max_results=max_results)

    if "error" in result and not result["videos"]:
        raise HTTPException(status_code=500, detail=result["error"])

    return JSONResponse(
        content=result,
        media_type="application/json; charset=utf-8"
    )