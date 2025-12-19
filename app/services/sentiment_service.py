import yfinance as yf
from app.ml.finbert import analyze_sentiment
from app.services.stock_service import format_symbol


def get_stock_sentiment(market: str, symbol: str):
    yf_symbol = format_symbol(market, symbol)
    ticker = yf.Ticker(yf_symbol)

    news_items = ticker.news[:5]  # limit for speed

    aggregated = {"positive": 0.0, "neutral": 0.0, "negative": 0.0}
    processed_news = []

    if not news_items:
        return {
            "symbol": yf_symbol,
            "overall_sentiment": "Neutral",
            "confidence": 0.0,
            "scores": aggregated,
            "news": []
        }

    # for item in news_items:
    #     content = item.get("content", {})

    #     title = content.get("title") or item.get("title") or "Market news update"
    #     summary = content.get("summary") or ""

    #     text = f"{title}. {summary}"

    #     sentiment, scores = analyze_sentiment(text)

    #     for k in aggregated:
    #         aggregated[k] += scores[k]

    #     processed_news.append({
    #         "title": title,
    #         "summary": summary,
    #         "sentiment": sentiment.capitalize(),
    #         "url": content.get("canonicalUrl", {}).get("url", "")
    #     })
    
    for item in news_items:
        content = item.get("content", {})

        title = (
            content.get("title")
            or item.get("title")
            or "Market news update"
        )

        summary = (
            content.get("summary")
            or item.get("summary")
            or ""
        )

        # 🔥 BULLETPROOF URL EXTRACTION
        url = None

        if "canonicalUrl" in content:
            canonical = content.get("canonicalUrl")
            if isinstance(canonical, dict):
                url = canonical.get("url")

        if not url and "link" in item:
            url = item.get("link")

        if not url and "uuid" in item:
            url = f"https://finance.yahoo.com/news/{item['uuid']}"

        text = f"{title}. {summary}"

        sentiment, scores = analyze_sentiment(text)

        for k in aggregated:
            aggregated[k] += scores[k]

        processed_news.append({
            "title": title,
            "summary": summary,
            "sentiment": sentiment.capitalize(),
            "url": url
        })

    total = sum(aggregated.values())
    for k in aggregated:
        aggregated[k] /= total

    overall_sentiment = max(aggregated, key=aggregated.get).capitalize()
    confidence = round(aggregated[overall_sentiment.lower()], 2)
    
    


    return {
        "symbol": yf_symbol,
        "overall_sentiment": overall_sentiment,
        "confidence": confidence,
        "scores": aggregated,
        "news": processed_news
    }
