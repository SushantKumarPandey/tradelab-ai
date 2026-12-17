def test_login_success(client):
    r=client.post('/auth/login',json={'email':'demo@tradelab.de','password':'demo1234'})
    assert r.status_code==200 and r.json()['access_token']
def test_login_failure(client):
    r=client.post('/auth/login',json={'email':'demo@tradelab.de','password':'wrong'})
    assert r.status_code in (400,401,403)
def test_sell_exceeds(client):
    t=client.post('/auth/login',json={'email':'demo@tradelab.de','password':'demo1234'}).json()['access_token']
    r=client.post('/trades/sell',headers={'Authorization':'Bearer '+t},json={'symbol':'BTCUSDT','quantity':'999'})
    assert r.status_code>=400
