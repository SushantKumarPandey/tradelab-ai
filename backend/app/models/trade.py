from sqlalchemy import String, ForeignKey, Numeric, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column
from app.core.db import Base
class Trade(Base):
    __tablename__='trades'
    id:Mapped[int]=mapped_column(primary_key=True)
    user_id:Mapped[int]=mapped_column(ForeignKey('users.id'))
    symbol:Mapped[str]=mapped_column(String(20))
    side:Mapped[str]=mapped_column(String(4))
    quantity:Mapped[float]=mapped_column(Numeric(18,8))
    price:Mapped[float]=mapped_column(Numeric(18,2))
    created_at:Mapped[object]=mapped_column(DateTime,server_default=func.now())
class Position(Base):
    __tablename__='positions'
    id:Mapped[int]=mapped_column(primary_key=True)
    user_id:Mapped[int]=mapped_column(ForeignKey('users.id'))
    symbol:Mapped[str]=mapped_column(String(20))
    quantity:Mapped[float]=mapped_column(Numeric(18,8),default=0)
    avg_price:Mapped[float]=mapped_column(Numeric(18,2),default=0)
