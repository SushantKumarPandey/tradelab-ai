from app.agent.tools import get_price, get_portfolio
from app.agent.rag import search_notes
from app.services.watchlist_service import list_watchlist
from app.services.trade_service import history
def answer(db,user,message):
    text=message.lower()
    if 'watchlist' in text:
        items=[x.symbol for x in list_watchlist(db,user.id)]; return f'Your watchlist: {items or "empty"}.'
    if 'history' in text or 'trades' in text:
        trades=history(db,user.id)[:5]; return 'Recent trades: '+str([(t.side,t.symbol,str(t.quantity)) for t in trades])
    if 'portfolio' in text or 'balance' in text:
        return f"Your portfolio: {get_portfolio(db,user)}. Virtual money only."
    for s in ['btc','eth','sol','xrp','ada']:
        if s in text:
            p=get_price(s); return f"{p['symbol']} price: {p['price']} USD. Paper trading only." if p else 'Price not available.'
    notes=search_notes(message); return notes[0]['text']+' Ask price, portfolio, watchlist or history.'
