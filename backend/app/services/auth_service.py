from sqlalchemy.orm import Session
from app.models.user import User
from app.core.security import hash_password, verify_password, create_token
MAX_USERS=20
def register_user(db,email,password):
    if db.query(User).count()>=MAX_USERS: return 'full'
    if db.query(User).filter(User.email==email).first(): return None
    user=User(email=email,password_hash=hash_password(password)); db.add(user); db.commit(); db.refresh(user); return user
def login_user(db,email,password):
    user=db.query(User).filter(User.email==email).first()
    if not user or not verify_password(password,user.password_hash): return None
    return create_token(user.id)
