from fastapi import FastAPI
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from app.routers.chess_router import router as chess_router
from app.routers.search_router import router as search_router
from app.routers.video_router import router as video_router

app = FastAPI(
    title="FFE Chess Agent API",
    version="0.1.0",
    description="Agent IA pour l'apprentissage des ouvertures aux échecs - FFE"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200", "http://127.0.0.1:4200"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chess_router)
app.include_router(search_router)
app.include_router(video_router)

@app.get("/api/v1/healthcheck")
def healthcheck():
    return JSONResponse(
        content={"status": "ok", "message": "FFE Chess Agent is running 🎉"},
        media_type="application/json; charset=utf-8"
    )