from fastapi import FastAPI
from fastapi.responses import JSONResponse
import json
from app.routers.chess_router import router as chess_router
from app.routers.search_router import router as search_router

app = FastAPI(
    title="FFE Chess Agent API",
    version="0.1.0",
    description="Agent IA pour l'apprentissage des ouvertures aux échecs - FFE"
)

app.include_router(chess_router)
app.include_router(search_router)

@app.get("/api/v1/healthcheck")
def healthcheck():
    return JSONResponse(
        content={"status": "ok", "message": "FFE Chess Agent is running 🎉"},
        media_type="application/json; charset=utf-8"
    )