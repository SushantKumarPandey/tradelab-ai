from fastapi import FastAPI

app = FastAPI(title="TradeLab AI")


@app.get("/health")
def health():
    return {"status": "ok"}
