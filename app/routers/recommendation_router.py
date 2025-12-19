from fastapi import APIRouter
from app.services.recommendation_service import recommend_stock
from app.schemas.recommendation_schema import RecommendationResponse

router = APIRouter()


@router.get(
    "/{market}/{symbol}/recommendation",
    response_model=RecommendationResponse
)
def stock_recommendation(market: str, symbol: str):
    """
    market: nse | nasdaq
    symbol: TCS, INFY, AAPL
    """
    return recommend_stock(market, symbol)


#  python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
#  source venv/bin/activate