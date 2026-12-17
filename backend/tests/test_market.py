from app.services.market_service import SYMBOLS
def test_symbols(): assert 'BTCUSDT' in SYMBOLS and len(SYMBOLS)==5
