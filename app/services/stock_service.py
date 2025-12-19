import yfinance as yf


def format_symbol(market: str, symbol: str) -> str:
    market = market.lower()

    if market == "nse":
        return f"{symbol.upper()}.NS"
    elif market == "nasdaq":
        return symbol.upper()
    else:
        raise ValueError("Market must be 'nse' or 'nasdaq'")


def get_stock_overview(market: str, symbol: str):
    try:
        yf_symbol = format_symbol(market, symbol)
        ticker = yf.Ticker(yf_symbol)

        info = ticker.info
        hist = ticker.history(period="1mo")

        return {
            "symbol": yf_symbol,
            "company": info.get("longName"),
            "current_price": info.get("currentPrice"),
            "fundamentals": {
                "market_cap": info.get("marketCap"),
                "pe_ratio": info.get("trailingPE"),
                "pb_ratio": info.get("priceToBook"),
                "debt_to_equity": info.get("debtToEquity"),
                "ebitda": info.get("ebitda"),
                "sector": info.get("sector"),
            },
            "price_history": {
                "close_prices": {
                    str(date.date()): float(price)
                    for date, price in hist["Close"].dropna().items()
                }
            }
        }

    except Exception as e:
        return {
            "symbol": symbol,
            "company": None,
            "current_price": None,
            "fundamentals": {},
            "price_history": {"close_prices": {}},
            "error": str(e)
        }
