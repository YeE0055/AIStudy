#> - `POST /books/`：Body 接收 Book（title 必填 ≤50字、price >0、isbn 可选）
#> - `GET /books/{book_id}`：Path 参数 int
#> - `GET /books/`：Query 参数 `keyword`（可选，≤30字）、`page`（默认 1，≥1）
#> - POST 接口加 response_model

from fastapi import FastAPI,Query
from pydantic import BaseModel, Field
from fastapi.responses import JSONResponse

app = FastAPI()

class Book(BaseModel):
    title: str = Field(...,max_length=50)
    price: float = Field(...,gt=0)
    isbn: str =Field(default=None,max_length=20)

@app.post("/books/", response_model=Book)
async def create_book(book: Book):
    return book 

@app.get("/books/{book_id}")
async def get_book(book_id: int):
    return JSONResponse(content={"book_id": book_id})

@app.get("/books/")
async def list_books(keyword: str = Field(default=None, max_length=30), page: int = Field(default=1, ge=1)):
    return JSONResponse(content={"keyword": keyword, "page": page}) 

