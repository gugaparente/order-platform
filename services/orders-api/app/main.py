from fastapi import FastAPI

app = FastAPI(title="orders-api")


@app.get("/health")
def health() -> dict[str, str]:
    """Indica se a API está funcionando."""
    return {"status": "ok"}
