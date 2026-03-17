
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import backend.db as db

app = FastAPI()

class WatchCreate(BaseModel):
    url: str
    type: str  # price, stock, both
    interval: str  # 15min, hourly, daily
    selector: Optional[str] = None
    keyword: Optional[str] = None

class Watch(BaseModel):
    id: int
    url: str
    type: str
    interval: str
    selector: Optional[str]
    keyword: Optional[str]

@app.on_event("startup")
def startup():
    db.init_db()

@app.post("/watches", response_model=Watch)
def add_watch(watch: WatchCreate):
    watch_id = db.add_watch(watch.url, watch.type, watch.interval, watch.selector, watch.keyword)
    return Watch(id=watch_id, **watch.dict())

@app.get("/watches", response_model=List[Watch])
def list_watches():
    watches = db.get_watches()
    return [Watch(**w) for w in watches]

@app.delete("/watches/{watch_id}")
def delete_watch(watch_id: int):
    db.delete_watch(watch_id)
    return {"status": "deleted"}
