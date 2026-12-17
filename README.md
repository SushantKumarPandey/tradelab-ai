# TradeLab AI

Paper trading and market analytics with AI agent. Virtual money only, no real trading, no investment advice.

Stack: Vue 3 + TypeScript, FastAPI, PostgreSQL/pgvector, Docker, Kubernetes, GitHub Actions.

Demo login: demo@tradelab.de / demo1234

Run: docker compose up --build
Backend: http://localhost:8000/docs
Frontend: cd frontend && npm install && npm run dev

Structure: frontend/ backend/app/{api,services,models,schemas,core,agent} infra/k8s docs/
