from fastapi import APIRouter
from app.services.stock_service import get_stock_overview
from app.schemas.stock_schema import StockOverviewResponse

router = APIRouter()


@router.get(
    "/{market}/{symbol}",
    response_model=StockOverviewResponse
)
def stock_overview(market: str, symbol: str):
    """
    market: nse | nasdaq
    symbol: TCS, INFY, AAPL, MSFT
    """
    return get_stock_overview(market, symbol)
