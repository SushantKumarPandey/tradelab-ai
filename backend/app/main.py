from fastapi import FastAPI, Depends, HTTPException, Header
from sqlalchemy.orm import Session
from app.db import Base, engine, get_db
from app.models import User
from app.schemas import RegisterIn, UserOut, TokenOut
from app.security import hash_password, verify_password, create_token, decode_token

Base.metadata.create_all(bind=engine)
app = FastAPI(title='TradeLab AI')

@app.get('/health')
def health():
    return {'status': 'ok'}

@app.post('/auth/register', response_model=UserOut)
def register(data: RegisterIn, db: Session = Depends(get_db)):
    if db.query(User).filter(User.email == data.email).first():
        raise HTTPException(400, 'email already registered')
    user = User(email=data.email, password_hash=hash_password(data.password))
    db.add(user); db.commit(); db.refresh(user)
    return user

@app.post('/auth/login', response_model=TokenOut)
def login(data: RegisterIn, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == data.email).first()
    if not user or not verify_password(data.password, user.password_hash):
        raise HTTPException(401, 'wrong email or password')
    return {'access_token': create_token(user.id)}

def current_user(authorization: str = Header(default=''), db: Session = Depends(get_db)):
    token = authorization.replace('Bearer ', '')
    user_id = decode_token(token)
    user = db.query(User).filter(User.id == user_id).first() if user_id else None
    if not user: raise HTTPException(401, 'not logged in')
    return user

@app.get('/me', response_model=UserOut)
def me(user: User = Depends(current_user)):
    return user
