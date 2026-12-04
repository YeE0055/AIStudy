#嵌套BaseModel
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Image(BaseModel):
    url: str
    name: str | None = None

class Item(BaseModel):
    name: str 
    image : Image

@app.post("/items/")
def create_item(item: Item):
    return {"图片地址：" : item.image.url}