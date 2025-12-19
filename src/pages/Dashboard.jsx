import { useState } from "react";
import { getOverview, getSentiment, getRecommendation } from "../services/api";

export default function Dashboard() {
  const [market, setMarket] = useState("nse");
  const [symbol, setSymbol] = useState("");
  const [overview, setOverview] = useState(null);
  const [sentiment, setSentiment] = useState(null);
  const [recommendation, setRecommendation] = useState(null);
  const [loading, setLoading] = useState(false);

  const analyzeStock = async () => {
    if (!symbol) return;

    setLoading(true);

    try {
      const [o, s, r] = await Promise.all([
        getOverview(market, symbol),
        getSentiment(market, symbol),
        getRecommendation(market, symbol),
      ]);

      setOverview(o.data);
      setSentiment(s.data);
      setRecommendation(r.data);
    } catch (err) {
      console.error("Analyze failed:", err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ padding: 24, maxWidth: 900, margin: "auto" }}>
      <h1>📈 StockSense AI</h1>

      {/* Controls */}
      <div style={{ display: "flex", gap: 12, marginBottom: 24 }}>
        <select value={market} onChange={(e) => setMarket(e.target.value)}>
          <option value="nse">NSE</option>
          <option value="nasdaq">NASDAQ</option>
        </select>

        <input
          placeholder="Stock symbol (TCS, AAPL)"
          value={symbol}
          onChange={(e) => setSymbol(e.target.value.toUpperCase())}
        />

        <button onClick={analyzeStock} disabled={loading}>
          {loading ? "Analyzing..." : "Analyze"}
        </button>
      </div>

      {/* Overview */}
      {overview && (
        <div style={{ marginBottom: 24 }}>
          <h2>{overview.company}</h2>
          <p>Price: {overview.current_price}</p>
          <p>PE: {overview.fundamentals?.pe_ratio}</p>
        </div>
      )}

      {/* Sentiment */}
      {sentiment && (
        <div style={{ marginBottom: 24 }}>
          <h3>📰 News Sentiment</h3>

          <p>
            Positive: {(sentiment.scores?.positive * 100).toFixed(2)}% <br />
            Neutral: {(sentiment.scores?.neutral * 100).toFixed(2)}% <br />
            Negative: {(sentiment.scores?.negative * 100).toFixed(2)}%
          </p>

          {sentiment.news?.length > 0 ? (
            <ul>
              {sentiment.news.map((n, i) => (
                <li key={i}>
                  {n.url ? (
                    <a
                      href={n.url}
                      target="_blank"
                      rel="noreferrer"
                      style={{
                        color: "#4ea1ff",
                        textDecoration: "none",
                      }}
                    >
                      {n.title || "News headline unavailable"}
                    </a>
                  ) : (
                    n.title || "News headline unavailable"
                  )}
                </li>
              ))}
            </ul>
          ) : (
            <p>No recent news articles found.</p>
          )}
        </div>
      )}

      {/* Recommendation */}
      {recommendation && (
        <div style={{ marginBottom: 24 }}>
          <h3>Recommended Stock: {recommendation.recommended_stock}</h3>

          <ul>
            {recommendation.reasons?.map((r, i) => (
              <li key={i}>{r}</li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
}
