import urllib.request, json
SYMBOLS=['BTCUSDT','ETHUSDT','SOLUSDT','XRPUSDT','ADAUSDT']
def get_prices():
    try:
        url='https://api.binance.com/api/v3/ticker/price?symbols='+json.dumps(SYMBOLS).replace(' ','')
        with urllib.request.urlopen(url,timeout=5) as r: data=json.loads(r.read())
        return [{'symbol':d['symbol'],'price':d['price']} for d in data]
    except Exception:
        return [{'symbol':s,'price':None} for s in SYMBOLS]
