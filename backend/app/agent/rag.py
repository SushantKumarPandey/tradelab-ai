# Light RAG: small market notes, keyword search first, pgvector later
NOTES=[{'title':'Bitcoin','text':'BTC is the largest crypto asset, high volatility.'},{'title':'Paper trading','text':'Paper trading uses virtual money to practice without risk.'},{'title':'Portfolio','text':'Diversification spreads risk across assets.'}]
def search_notes(query):
    q=query.lower()
    return [n for n in NOTES if q in n['title'].lower() or q in n['text'].lower()] or NOTES[:1]
