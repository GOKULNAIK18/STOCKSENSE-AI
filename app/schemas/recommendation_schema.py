from pydantic import BaseModel
from typing import Dict, List


class StockScore(BaseModel):
    symbol: str
    score: float


class RecommendationResponse(BaseModel):
    selected_stock: str
    recommended_stock: str
    reason: List[str]
    scores: Dict[str, float]
