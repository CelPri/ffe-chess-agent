from fastapi import FastAPI
from app.routers.chess_router import router as chess_router

app = FastAPI(
    title="FFE Chess Agent API",
    version="0.1.0",
    description="Agent IA pour l'apprentissage des ouvertures aux échecs - FFE"
)

app.include_router(chess_router)

@app.get("/api/v1/healthcheck")
def healthcheck():
    return {"status": "ok", "message": "FFE Chess Agent is running 🎉"}
