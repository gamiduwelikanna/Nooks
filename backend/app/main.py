from fastapi import FastAPI

app = FastAPI(title="Nooks API")


@app.get("/health")
def health():
    return {"status": "ok"}
