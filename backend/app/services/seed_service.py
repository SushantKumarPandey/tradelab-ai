from sqlalchemy.orm import Session
from app.models.user import User
from app.core.security import hash_password
DEMO_EMAIL='demo@tradelab.de'
DEMO_PASSWORD='demo1234'
def seed_demo(db: Session):
    if not db.query(User).filter(User.email==DEMO_EMAIL).first():
        db.add(User(email=DEMO_EMAIL,password_hash=hash_password(DEMO_PASSWORD),virtual_balance=10000))
        db.commit()
