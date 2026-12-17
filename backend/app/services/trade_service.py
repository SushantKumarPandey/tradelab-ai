from decimal import Decimal
from app.models.trade import Trade, Position
from app.models.user import User
def _position(db,user_id,symbol):
    p=db.query(Position).filter(Position.user_id==user_id,Position.symbol==symbol).first()
    if not p: p=Position(user_id=user_id,symbol=symbol,quantity=0,avg_price=0); db.add(p); db.flush()
    return p
def buy(db,user,symbol,quantity,price):
    symbol=symbol.upper(); cost=Decimal(quantity)*Decimal(price)
    if Decimal(user.virtual_balance)<cost: return None
    p=_position(db,user.id,symbol)
    total_qty=Decimal(p.quantity)+Decimal(quantity)
    p.avg_price=(Decimal(p.quantity)*Decimal(p.avg_price)+cost)/total_qty if total_qty else price
    p.quantity=total_qty; user.virtual_balance=Decimal(user.virtual_balance)-cost
    t=Trade(user_id=user.id,symbol=symbol,side='buy',quantity=quantity,price=price); db.add(t); db.commit(); db.refresh(t); return t
def sell(db,user,symbol,quantity,price):
    symbol=symbol.upper(); p=_position(db,user.id,symbol)
    if Decimal(p.quantity)<Decimal(quantity): return None
    p.quantity=Decimal(p.quantity)-Decimal(quantity)
    user.virtual_balance=Decimal(user.virtual_balance)+Decimal(quantity)*Decimal(price)
    t=Trade(user_id=user.id,symbol=symbol,side='sell',quantity=quantity,price=price); db.add(t); db.commit(); db.refresh(t); return t
def portfolio(db,user):
    positions=db.query(Position).filter(Position.user_id==user.id,Position.quantity>0).all()
    invested=sum(Decimal(p.quantity)*Decimal(p.avg_price) for p in positions)
    return {'cash':str(user.virtual_balance),'invested':str(invested),'positions':[{'symbol':p.symbol,'quantity':str(p.quantity),'avg_price':str(p.avg_price)} for p in positions]}
def history(db,user_id): return db.query(Trade).filter(Trade.user_id==user_id).order_by(Trade.id.desc()).all()
