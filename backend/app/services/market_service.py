import urllib.request, json
SYMBOLS=['BTCUSDT','ETHUSDT','SOLUSDT','XRPUSDT','ADAUSDT']
IDS={'BTCUSDT':'bitcoin','ETHUSDT':'ethereum','SOLUSDT':'solana','XRPUSDT':'ripple','ADAUSDT':'cardano'}
def get_prices():
    try:
        url='https://api.coingecko.com/api/v3/simple/price?ids='+','.join(IDS.values())+'&vs_currencies=eur'
        req=urllib.request.Request(url,headers={'User-Agent':'TradeLabAI/1.0'})
        with urllib.request.urlopen(req,timeout=8) as r: data=json.loads(r.read())
        return [{'symbol':s,'price':str(data[IDS[s]]['eur'])} for s in SYMBOLS]
    except Exception:
        return [{'symbol':s,'price':None} for s in SYMBOLS]
def get_candles(symbol='BTCUSDT',interval='1m',limit=60):
    return []
