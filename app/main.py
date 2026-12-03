"""
Example FastAPI application.
"""

from fastapi import FastAPI, Path

app = FastAPI(title="FastAPI Service")


@app.get("/healthz")
def healthz() -> dict[str, str]:
    """
    Liveness and readiness probe.
    """
    return {"status": "ok"}


@app.get("/items/{item_id}")
def read_item(item_id: int = Path(gt=0), q: str | None = None) -> dict:
    """
    Return an item id and an optional query string.
    """
    return {"item_id": item_id, "q": q}
