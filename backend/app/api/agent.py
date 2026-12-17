from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
from app.core.db import get_db
from app.api.auth import current_user
from app.agent.chat import answer
router=APIRouter(tags=['agent'])
class ChatIn(BaseModel): message:str
@router.post('/agent/chat')
def chat(data:ChatIn,user=Depends(current_user),db:Session=Depends(get_db)): return {'answer':answer(db,user,data.message)}
