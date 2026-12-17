from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.db import get_db
from app.api.auth import current_user
from app.schemas.trade import TradeIn, TradeOut
from app.services import trade_service
router=APIRouter(tags=['trades'])
@router.post('/trades/buy',response_model=TradeOut)
def buy(data:TradeIn,user=Depends(current_user),db:Session=Depends(get_db)):
    t=trade_service.buy(db,user,data.symbol,data.quantity,data.price)
    if not t: raise HTTPException(400,'not enough virtual money')
    return t
@router.post('/trades/sell',response_model=TradeOut)
def sell(data:TradeIn,user=Depends(current_user),db:Session=Depends(get_db)):
    t=trade_service.sell(db,user,data.symbol,data.quantity,data.price)
    if not t: raise HTTPException(400,'not enough quantity')
    return t
@router.get('/portfolio')
def portfolio(user=Depends(current_user),db:Session=Depends(get_db)): return trade_service.portfolio(db,user)
@router.get('/trades',response_model=list[TradeOut])
def trades(user=Depends(current_user),db:Session=Depends(get_db)): return trade_service.history(db,user.id)
