"""FastAPI backend. Run with:  uvicorn backend.app.main:app --reload"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.app.routers import data

app = FastAPI(title="NIFTY Options Lab API", version="0.1.0")
app.add_middleware(
    CORSMiddleware, allow_origins=["http://localhost:5173"], allow_methods=["*"], allow_headers=["*"]
)
app.include_router(data.router, prefix="/api")


@app.get("/api/health")
def health():
    return {"status": "ok"}
