from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException

from app.db import init_db, record_visit

ITEMS = {1: "book", 2: "pen"}


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(title="devops-app", lifespan=lifespan)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/items/{item_id}")
def get_item(item_id: int):
    if item_id not in ITEMS:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"id": item_id, "name": ITEMS[item_id]}


@app.get("/add")
def add_numbers(a: int, b: int):
    return {"result": a + b}


@app.get("/visits")
def visits():
    return {"visits": record_visit()}
