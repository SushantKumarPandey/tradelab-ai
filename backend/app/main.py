from fastapi import FastAPI
from app.core.db import Base, engine
from app.models import user  # noqa
from app.api import auth
Base.metadata.create_all(bind=engine)
app = FastAPI(title='TradeLab AI')
app.include_router(auth.router)
@app.get('/health')
def health():
    return {'status': 'ok'}
