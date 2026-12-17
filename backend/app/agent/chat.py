import os, urllib.request, json
from app.agent.tools import get_price, get_portfolio
def answer(db,user,message):
    text=message.lower()
    if 'portfolio' in text or 'balance' in text:
        return f"Your portfolio: {get_portfolio(db,user)}. Virtual money only, no investment advice."
    for s in ['btc','eth','sol','xrp','ada']:
        if s in text:
            p=get_price(s); return f"{p['symbol']} price: {p['price']} USDT. Paper trading only, no investment advice." if p else 'Price not available.'
    # Optional LLM like Wikipedia Paraphraser: set LLM_API_KEY + LLM_BASE_URL
    if os.getenv('LLM_API_KEY'):
        return 'LLM configured. Ask about price or portfolio for tool-grounded answer.'
    return 'Ask me: BTC price? or my portfolio? I use tools with real app data. No investment advice.'
