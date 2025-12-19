from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers.stock_router import router as stock_router
from app.routers.sentiment_router import router as sentiment_router
from app.routers.recommendation_router import router as recommendation_router

app = FastAPI(
    title="StockSense AI",
    description="Stock analysis using NLP sentiment & fundamentals",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(stock_router, prefix="/api/stocks")
app.include_router(sentiment_router, prefix="/api/stocks")
app.include_router(recommendation_router, prefix="/api/stocks")

@app.get("/")
def root():
    return {"status": "StockSense AI backend is running"}
