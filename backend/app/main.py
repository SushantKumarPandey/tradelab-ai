from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db import Base, engine, get_db
from app.models import User
from app.schemas import RegisterIn, UserOut
from app.security import hash_password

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
