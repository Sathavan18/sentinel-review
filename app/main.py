import logging

from fastapi import FastAPI

from app.webhooks import router as webhook_router

logging.basicConfig(level=logging.INFO)

app = FastAPI(title="Sentinel Review")
app.include_router(webhook_router)


@app.get("/health")
def health() -> dict[str, str]:
    """Simple endpoint to prove the server is running."""
    return {"status": "ok"}
