from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse
from app.services.embedding_service import search_similar_chunks
from app.data.load_data import load_all_openings

router = APIRouter(prefix="/api/v1", tags=["Search"])

@router.on_event("startup")
async def startup_load_data():
    try:
        load_all_openings()
    except Exception as e:
        print(f"Erreur au chargement des données : {e}")

@router.get("/vector-search/{query}")
async def vector_search(query: str, top_k: int = 3):
    if not query or len(query.strip()) == 0:
        raise HTTPException(status_code=400, detail="Requête vide")

    results = search_similar_chunks(query, top_k=top_k)

    if not results:
        return JSONResponse(
            content={"query": query, "results": [], "message": "Aucun résultat trouvé"},
            media_type="application/json; charset=utf-8"
        )

    if "error" in results[0]:
        raise HTTPException(status_code=500, detail=results[0]["error"])

    return JSONResponse(
        content={"query": query, "results": results},
        media_type="application/json; charset=utf-8"
    )