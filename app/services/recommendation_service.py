from app.services.stock_service import get_stock_overview
from app.services.sentiment_service import get_stock_sentiment

# Peer stocks by sector (demo mapping)
PEER_MAP = {
    "IT": ["INFY", "WIPRO", "HCLTECH", "TECHM"],
    "TECH_US": ["AAPL", "MSFT", "GOOGL", "META"]
}


def normalize(value, max_value):
    if value is None or max_value == 0:
        return 0
    return min(value / max_value, 1)


def compute_score(sentiment, fundamentals):
    score = 0.0

    # Sentiment score (FinBERT)
    score += 0.4 * sentiment["scores"]["positive"]

    # Valuation (lower PE is better)
    pe = fundamentals.get("pe_ratio")
    if pe and pe > 0:
        score += 0.25 * (1 / pe)

    # Debt (lower is better)
    debt = fundamentals.get("debt_to_equity")
    if debt is not None:
        score += 0.20 * (1 / (1 + debt))

    # EBITDA (higher is better)
    ebitda = fundamentals.get("ebitda")
    if ebitda and ebitda > 0:
        score += 0.15 * normalize(ebitda, 1e12)

    return round(score, 3)


def get_peers(symbol: str, market: str):
    if market.lower() == "nse":
        return PEER_MAP["IT"]
    return PEER_MAP["TECH_US"]


def recommend_stock(market: str, symbol: str):
    peers = get_peers(symbol, market)

    scores = {}

    for peer in peers:
        try:
            overview = get_stock_overview(market, peer)
            sentiment = get_stock_sentiment(market, peer)

            fundamentals = overview.get("fundamentals", {})
            score = compute_score(sentiment, fundamentals)

            scores[peer] = score
        except Exception as e:
            print(f"[WARN] Skipping {peer}: {e}")

    # 🚨 Safety check
    if not scores:
        return {
            "selected_stock": symbol,
            "recommended_stock": symbol,
            "scores": {},
            "reasons": ["Insufficient data to generate recommendation"]
        }

    best_stock = max(scores, key=scores.get)

    if best_stock != symbol:
        reasons = [
            f"{best_stock} shows stronger positive news sentiment",
            "More attractive valuation metrics",
            "Healthier debt structure",
            "Higher combined fundamental score"
        ]
    else:
        reasons = [
            "Selected stock already has the strongest sentiment + fundamentals",
            "No better peer found at the moment"
        ]

    return {
        "selected_stock": symbol,
        "recommended_stock": best_stock,
        "scores": scores,
        "reason": reasons
    }
