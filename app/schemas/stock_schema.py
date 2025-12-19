from pydantic import BaseModel
from typing import Dict, Optional


class PriceHistory(BaseModel):
    close_prices: Dict[str, float]


class Fundamentals(BaseModel):
    market_cap: Optional[int]
    pe_ratio: Optional[float]
    pb_ratio: Optional[float]
    debt_to_equity: Optional[float]
    ebitda: Optional[int]
    sector: Optional[str]


class StockOverviewResponse(BaseModel):
    symbol: str
    company: Optional[str]
    current_price: Optional[float]
    fundamentals: Fundamentals
    price_history: PriceHistory
