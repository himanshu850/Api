from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

items = {}

class Item(BaseModel):
    id: int | None = None
    name: str
    price: float

@app.get("/")
def root():
    return {"message": "CRUD API"}

@app.post("/items", status_code=201)
def create_item(item: Item):
    global next_id
    item.id = next_id
    items[next_id] = item
    next_id += 1
    return item

@app.get("items")
def get_items():
    return list(items.values())

@app.get("/items/{item_id}")
def get_items(item_id: int):
    if item_id not in items:
        raise HTTPException(status_code=404)
    return items[item_id]

@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    if item_id not in items:
        raise HTTPException(status_code=404)
    item.id = item_id
    items[item_id] = item
    return item

@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    if item_id not in items:
        raise HTTPException(status_code=404)
    del items[item_id]
    return{"deleted"}

