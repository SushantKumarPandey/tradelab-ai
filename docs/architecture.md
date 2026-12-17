# Architecture

```
Vue 3 TypeScript (Vercel)
  -> FastAPI (Vercel serverless / Docker local)
     -> SQLite demo DB live / PostgreSQL local Docker
     -> CoinGecko market-price API (EUR)
     -> Rule-based assistant + optional Groq LLM
```
Docker/Kubernetes manifests are learning examples, not production deployment.
Screenshot: see live demo https://tradelab-ai-woad.vercel.app
