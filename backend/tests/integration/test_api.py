def test_health(client): assert client.get('/health').json()=={'status':'ok'}
def test_prices(client): assert client.get('/market/prices').status_code==200
