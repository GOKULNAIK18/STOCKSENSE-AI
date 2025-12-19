from fastapi import APIRouter
from app.services.sentiment_service import get_stock_sentiment
from app.schemas.sentiment_schema import SentimentResponse

router = APIRouter()


@router.get(
    "/{market}/{symbol}/sentiment",
    response_model=SentimentResponse
)
def stock_sentiment(market: str, symbol: str):
    """
    market: nse | nasdaq
    symbol: TCS, INFY, AAPL
    """
    return get_stock_sentiment(market, symbol)
