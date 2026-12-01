from fastapi import FastAPI
from pydantic import BaseModel,Field

app = FastAPI()

class Item(BaseModel):
    name: str = Field(...)
    description: str = Field(default="111")
    price: float = Field(default=..., gt=0, max_length=50)
    tax: float = Field(default=10.5, gt=0, max_length=50)

@app.post("/items/")
async def create_item(item: Item):
    return item
