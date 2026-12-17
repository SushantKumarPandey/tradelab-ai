from fastapi import FastAPI
from app.core.db import Base, engine, SessionLocal
from app.models import user  # noqa
from app.api import auth
from app.services.seed_service import seed_demo
Base.metadata.create_all(bind=engine)
seed_demo(SessionLocal())
app=FastAPI(title='TradeLab AI')
app.include_router(auth.router)
@app.get('/health')
def health(): return {'status':'ok'}
