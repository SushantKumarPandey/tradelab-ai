from app.services.market_service import get_prices
from app.services.trade_service import portfolio
def get_price(symbol):
    for p in get_prices():
        if symbol.upper() in p['symbol']: return p
    return None
def get_portfolio(db,user): return portfolio(db,user)
