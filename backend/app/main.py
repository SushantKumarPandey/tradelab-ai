from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import agent, alerts, auth, market, trades
from app.api import watchlist as watchlist_api
from app.core.db import Base, SessionLocal, engine
from app.models import alert, trade, user, watchlist  # noqa: F401
from app.services.seed_service import seed_demo

Base.metadata.create_all(bind=engine)
seed_demo(SessionLocal())

app = FastAPI(title="TradeLab AI")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

for router in [
    auth.router,
    watchlist_api.router,
    trades.router,
    market.router,
    agent.router,
    alerts.router,
]:
    app.include_router(router)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
