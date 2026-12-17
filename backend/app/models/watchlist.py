from sqlalchemy import String, ForeignKey, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column
from app.core.db import Base
class Watchlist(Base):
    __tablename__='watchlist'
    __table_args__=(UniqueConstraint('user_id','symbol'),)
    id:Mapped[int]=mapped_column(primary_key=True)
    user_id:Mapped[int]=mapped_column(ForeignKey('users.id'))
    symbol:Mapped[str]=mapped_column(String(20))
