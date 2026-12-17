# TradeLab AI ⭐ Demo

[![CI](https://github.com/SushantKumarPandey/tradelab-ai/actions/workflows/ci.yml/badge.svg)](https://github.com/SushantKumarPandey/tradelab-ai/actions)

Live demo: https://tradelab-ai-woad.vercel.app
Intro: https://tradelab-ai-woad.vercel.app/intro
Demo login: demo@tradelab.de / demo1234 (max 20 users)

Paper trading demo, virtual money only, no real trading, no investment advice.

## Stack
Vue 3 TypeScript, FastAPI, PostgreSQL/pgvector, Docker, Kubernetes, GitHub Actions, Vercel, Groq free LLM optional, DiceBear avatar.

## Features
Live prices, register/login, watchlist, paper buy/sell, portfolio, trade history, alerts, AI avatar chat with tools + light RAG.

## Structure
frontend/src/{components,views,stores,services,router,assets}
backend/app/{api,services,repositories,models,schemas,core,agent}
infra/k8s, docs, backend/tests

## Run
```bash
docker compose up --build
cd frontend && npm install && npm run dev
```
