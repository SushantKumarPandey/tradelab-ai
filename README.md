# TradeLab AI — Educational Paper-Trading Demo

[![CI](https://github.com/SushantKumarPandey/tradelab-ai/actions/workflows/ci.yml/badge.svg)](https://github.com/SushantKumarPandey/tradelab-ai/actions)

Live: https://tradelab-ai-woad.vercel.app  
Demo: demo@tradelab.de / demo1234 (max 20 users, virtual money, no real trading, no investment advice)

## What it is
Student portfolio demo: Vue 3 TypeScript frontend, FastAPI backend, external CoinGecko market prices in EUR, paper buy/sell, portfolio, watchlist, alerts, rule-based AI assistant with simple note search + optional Groq LLM.
Chart is a demo graphic; candle endpoint is placeholder.
Live deployment: Vercel serverless + SQLite demo DB (can reset). Docker Compose shows PostgreSQL/pgvector-ready local setup; Kubernetes manifests are learning examples.

## Structure
frontend/src/{components,views,stores,services,router}
backend/app/{api,services,models,schemas,core,agent}
backend/tests/{unit,integration}, frontend/tests, infra/k8s, docs

## Run locally
Backend+DB: `docker compose up --build` (http://localhost:8000/health)
Frontend separately: `cd frontend && npm install && npm run dev` (http://localhost:5173)
Tests: `pytest backend/tests -q`
