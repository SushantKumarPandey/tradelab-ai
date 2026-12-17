from sqlalchemy import String, ForeignKey, Numeric
from sqlalchemy.orm import Mapped, mapped_column
from app.core.db import Base
class Alert(Base):
    __tablename__='alerts'
    id:Mapped[int]=mapped_column(primary_key=True)
    user_id:Mapped[int]=mapped_column(ForeignKey('users.id'))
    symbol:Mapped[str]=mapped_column(String(20))
    target_price:Mapped[float]=mapped_column(Numeric(18,2))
