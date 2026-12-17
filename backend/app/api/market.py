from fastapi import APIRouter
from app.services.market_service import get_prices
router=APIRouter(tags=['market'])
@router.get('/market/prices')
def prices(): return get_prices()
