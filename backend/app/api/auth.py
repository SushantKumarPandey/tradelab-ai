from fastapi import APIRouter, Depends, HTTPException, Header
from sqlalchemy.orm import Session
from app.core.db import get_db
from app.core.security import decode_token
from app.models.user import User
from app.schemas.auth import RegisterIn, UserOut, TokenOut
from app.services import auth_service
router=APIRouter(tags=['auth'])
@router.post('/auth/register',response_model=UserOut)
def register(data:RegisterIn,db:Session=Depends(get_db)):
    user=auth_service.register_user(db,data.email,data.password)
    if user=='full': raise HTTPException(403,'Demo full: max 20 users')
    if not user: raise HTTPException(400,'email already registered')
    return user
@router.post('/auth/login',response_model=TokenOut)
def login(data:RegisterIn,db:Session=Depends(get_db)):
    token=auth_service.login_user(db,data.email,data.password)
    if not token: raise HTTPException(401,'wrong email or password')
    return {'access_token':token}
def current_user(authorization:str=Header(default=''),db:Session=Depends(get_db)):
    user_id=decode_token(authorization.replace('Bearer ',''))
    user=db.query(User).filter(User.id==user_id).first() if user_id else None
    if not user: raise HTTPException(401,'not logged in')
    return user
@router.get('/me',response_model=UserOut)
def me(user:User=Depends(current_user)): return user
