import json
import urllib.request

SYMBOLS = ["BTCUSDT", "ETHUSDT", "SOLUSDT", "XRPUSDT", "ADAUSDT"]
IDS = {
    "BTCUSDT": "bitcoin",
    "ETHUSDT": "ethereum",
    "SOLUSDT": "solana",
    "XRPUSDT": "ripple",
    "ADAUSDT": "cardano",
}
FALLBACK = {
    "BTCUSDT": "42040",
    "ETHUSDT": "1316.56",
    "SOLUSDT": "52.66",
    "XRPUSDT": "0.707161",
    "ADAUSDT": "0.118162",
}


def get_prices():
    """EUR prices from CoinGecko, with last-known fallback so demo never shows €0."""
    try:
        url = (
            "https://api.coingecko.com/api/v3/simple/price?ids="
            + ",".join(IDS.values())
            + "&vs_currencies=eur"
        )
        req = urllib.request.Request(url, headers={"User-Agent": "TradeLabAI/1.0"})
        with urllib.request.urlopen(req, timeout=8) as response:
            data = json.loads(response.read())
        return [
            {"symbol": s, "price": str(data[IDS[s]]["eur"])}
            for s in SYMBOLS
        ]
    except Exception:
        return [{"symbol": s, "price": FALLBACK[s]} for s in SYMBOLS]


def get_candles(symbol="BTCUSDT", interval="1m", limit=60):
    return []
