import urllib.request, json
SYMBOLS=['BTCUSDT','ETHUSDT','SOLUSDT','XRPUSDT','ADAUSDT']
def get_prices():
    try:
        url='https://api.binance.com/api/v3/ticker/price?symbols='+json.dumps(SYMBOLS).replace(' ','')
        with urllib.request.urlopen(url,timeout=5) as r: data=json.loads(r.read())
        return [{'symbol':d['symbol'],'price':d['price']} for d in data]
    except Exception:
        return [{'symbol':s,'price':None} for s in SYMBOLS]
def get_candles(symbol='BTCUSDT',interval='1m',limit=60):
    try:
        url=f'https://api.binance.com/api/v3/klines?symbol={symbol}&interval={interval}&limit={limit}'
        with urllib.request.urlopen(url,timeout=5) as r: data=json.loads(r.read())
        return [{'time':d[0],'open':d[1],'high':d[2],'low':d[3],'close':d[4]} for d in data]
    except Exception:
        return []
