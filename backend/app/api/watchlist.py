from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.db import get_db
from app.api.auth import current_user
from app.schemas.watchlist import WatchlistIn, WatchlistOut
from app.services import watchlist_service
router=APIRouter(tags=['watchlist'])
@router.get('/watchlist',response_model=list[WatchlistOut])
def get_watchlist(user=Depends(current_user),db:Session=Depends(get_db)): return watchlist_service.list_watchlist(db,user.id)
@router.post('/watchlist',response_model=WatchlistOut)
def post_watchlist(data:WatchlistIn,user=Depends(current_user),db:Session=Depends(get_db)): return watchlist_service.add_watchlist(db,user.id,data.symbol)
@router.delete('/watchlist/{symbol}')
def delete_watchlist(symbol:str,user=Depends(current_user),db:Session=Depends(get_db)):
    if not watchlist_service.remove_watchlist(db,user.id,symbol): raise HTTPException(404,'not found')
    return {'ok':True}
