from fastapi import APIRouter
from app.services.market_service import get_prices, get_candles
router=APIRouter(tags=['market'])
@router.get('/market/prices')
def prices(): return get_prices()
@router.get('/market/candles/{symbol}')
def candles(symbol:str): return get_candles(symbol.upper())
