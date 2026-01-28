from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import json
import os

# Initialize FastAPI app
app = FastAPI(
    title="Item API",
    description="A simple REST API for managing items",
    version="1.0.0"
)

# Data model using Pydantic
class Item(BaseModel):
    id: Optional[int] = None
    name: str
    description: Optional[str] = None
    price: float

# File for storing data
DATA_FILE = "items.json"

# Helper functions to manage data persistence
def load_items() -> List[Item]:
    """Load items from JSON file."""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return [Item(**item) for item in json.load(f)]
    return []

def save_items(items: List[Item]):
    """Save items to JSON file."""
    with open(DATA_FILE, 'w') as f:
        json.dump([item.dict() for item in items], f, indent=2)

# API Endpoints

@app.get("/items", response_model=List[Item])
def get_all_items(skip: int = 0, limit: int = 10):
    """
    Retrieve all items with optional pagination.
    
    - **skip**: Number of items to skip (default: 0)
    - **limit**: Maximum number of items to return (default: 10)
    """
    items = load_items()
    return items[skip:skip + limit]

@app.get("/items/{item_id}", response_model=Item)
def get_item(item_id: int):
    """Retrieve a specific item by ID."""
    items = load_items()
    for item in items:
        if item.id == item_id:
            return item
    raise HTTPException(status_code=404, detail="Item not found")

@app.post("/items", response_model=Item, status_code=201)
def create_item(item: Item):
    """Create a new item."""
    items = load_items()
    
    # Generate new ID
    new_id = max([i.id for i in items], default=0) + 1
    item.id = new_id
    
    items.append(item)
    save_items(items)
    return item

@app.delete("/items/{item_id}", status_code=204)
def delete_item(item_id: int):
    """Delete an item by ID."""
    items = load_items()
    for i, item in enumerate(items):
        if item.id == item_id:
            items.pop(i)
            save_items(items)
            return
    raise HTTPException(status_code=404, detail="Item not found")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
