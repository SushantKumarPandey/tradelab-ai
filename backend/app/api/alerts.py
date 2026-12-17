from fastapi import APIRouter, Depends
from pydantic import BaseModel
from decimal import Decimal
from sqlalchemy.orm import Session
from app.core.db import get_db
from app.api.auth import current_user
from app.models.alert import Alert
router=APIRouter(tags=['alerts'])
class AlertIn(BaseModel): symbol:str; target_price:Decimal
@router.post('/alerts')
def create_alert(data:AlertIn,user=Depends(current_user),db:Session=Depends(get_db)):
    a=Alert(user_id=user.id,symbol=data.symbol.upper(),target_price=data.target_price); db.add(a); db.commit(); db.refresh(a); return {'id':a.id,'symbol':a.symbol,'target_price':str(a.target_price)}
@router.get('/alerts')
def list_alerts(user=Depends(current_user),db:Session=Depends(get_db)):
    return [{'id':a.id,'symbol':a.symbol,'target_price':str(a.target_price)} for a in db.query(Alert).filter(Alert.user_id==user.id).all()]
