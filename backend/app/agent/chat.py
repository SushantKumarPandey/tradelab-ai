import os, urllib.request, json
from app.agent.tools import get_price, get_portfolio
from app.agent.rag import search_notes
from app.services.watchlist_service import list_watchlist
from app.services.trade_service import history
def llm_answer(message, context):
    key=os.getenv('GROQ_API_KEY')
    if not key: return None
    try:
        body=json.dumps({'model':os.getenv('GROQ_MODEL','llama-3.3-70b-versatile'),'messages':[{'role':'system','content':'You are TradeLab AI demo coach. Simple language. No investment advice, no profit promise. Use context data.'},{'role':'user','content':message+'\nContext: '+context}],'max_tokens':300}).encode()
        req=urllib.request.Request('https://api.groq.com/openai/v1/chat/completions',data=body,headers={'Authorization':'Bearer '+key,'Content-Type':'application/json'})
        with urllib.request.urlopen(req,timeout=10) as r: data=json.loads(r.read())
        return data['choices'][0]['message']['content']
    except Exception:
        return None
def answer(db,user,message):
    text=message.lower()
    if 'watchlist' in text:
        items=[x.symbol for x in list_watchlist(db,user.id)]; return f'Your watchlist: {items or "empty"}.'
    if 'history' in text or 'trades' in text:
        trades=history(db,user.id)[:5]; return 'Recent trades: '+str([(t.side,t.symbol,str(t.quantity)) for t in trades])
    if 'portfolio' in text or 'balance' in text:
        p=get_portfolio(db,user); return f"Dein Portfolio: Cash €{float(p['cash']):,.2f}, investiert €{float(p['invested']):,.2f}, Positionen {len(p['positions'])}. Virtuelles Geld."
    for s in ['btc','eth','sol','xrp','ada']:
        if s in text:
            p=get_price(s); return f"{p['symbol']} Preis: €{float(p['price']):,.2f}. Paper trading only." if p else 'Price not available.'
    notes=search_notes(message)
    return llm_answer(message, notes[0]['text']) or (notes[0]['text']+' Ask price, portfolio, watchlist or history.')
