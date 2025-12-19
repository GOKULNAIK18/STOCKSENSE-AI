from pydantic import BaseModel
from typing import List, Dict


class NewsItem(BaseModel):
    title: str
    summary: str
    sentiment: str


class SentimentScores(BaseModel):
    positive: float
    neutral: float
    negative: float


class SentimentResponse(BaseModel):
    symbol: str
    overall_sentiment: str
    confidence: float
    scores: SentimentScores
    news: List[NewsItem]
