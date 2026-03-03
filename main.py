from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

app = FastAPI(title="Sample API", version="1.0.0")

# In-memory store
db: dict[int, dict] = {}
next_id = 1


class ItemCreate(BaseModel):
    name: str
    description: Optional[str] = None
    price: float


class ItemUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None


class Item(ItemCreate):
    id: int


@app.get("/")
def root():
    return {"message": "Welcome to the sample FastAPI app"}


@app.get("/items", response_model=list[Item])
def list_items():
    return list(db.values())


@app.get("/items/{item_id}", response_model=Item)
def get_item(item_id: int):
    if item_id not in db:
        raise HTTPException(status_code=404, detail="Item not found")
    return db[item_id]


@app.post("/items", response_model=Item, status_code=201)
def create_item(item: ItemCreate):
    global next_id
    new_item = {"id": next_id, **item.model_dump()}
    db[next_id] = new_item
    next_id += 1
    return new_item


@app.patch("/items/{item_id}", response_model=Item)
def update_item(item_id: int, updates: ItemUpdate):
    if item_id not in db:
        raise HTTPException(status_code=404, detail="Item not found")
    stored = db[item_id]
    for field, value in updates.model_dump(exclude_unset=True).items():
        stored[field] = value
    return stored


@app.delete("/items/{item_id}", status_code=204)
def delete_item(item_id: int):
    if item_id not in db:
        raise HTTPException(status_code=404, detail="Item not found")
    del db[item_id]
