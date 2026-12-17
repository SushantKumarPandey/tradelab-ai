from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.db import Base, engine, SessionLocal
from app.models import user, watchlist, trade, alert  # noqa
from app.api import auth, watchlist as watchlist_api, trades, market, agent, alerts
from app.services.seed_service import seed_demo
Base.metadata.create_all(bind=engine); seed_demo(SessionLocal())
app=FastAPI(title='TradeLab AI')
app.add_middleware(CORSMiddleware,allow_origins=['*'],allow_methods=['*'],allow_headers=['*'])
for r in [auth.router,watchlist_api.router,trades.router,market.router,agent.router,alerts.router]: app.include_router(r)
@app.get('/health')
def health(): return {'status':'ok'}
