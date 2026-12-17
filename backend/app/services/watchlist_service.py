from sqlalchemy.orm import Session
from app.models.watchlist import Watchlist
def list_watchlist(db,user_id): return db.query(Watchlist).filter(Watchlist.user_id==user_id).all()
def add_watchlist(db,user_id,symbol):
    symbol=symbol.upper()
    item=db.query(Watchlist).filter(Watchlist.user_id==user_id,Watchlist.symbol==symbol).first()
    if item: return item
    item=Watchlist(user_id=user_id,symbol=symbol); db.add(item); db.commit(); db.refresh(item); return item
def remove_watchlist(db,user_id,symbol):
    item=db.query(Watchlist).filter(Watchlist.user_id==user_id,Watchlist.symbol==symbol.upper()).first()
    if item: db.delete(item); db.commit(); return True
    return False
