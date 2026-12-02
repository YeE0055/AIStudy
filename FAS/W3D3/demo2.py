#依赖注入
from fastapi import Depends, FastAPI, Query


app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello World"}

async def common_parameters(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, le=60),
):
    return {"skip": skip, "limit": limit}

@app.get("/news/news_list")
async def get_news_list(commons=Depends(common_parameters)):
    return commons

@app.get("/user/user_list")
async def get_user_list(commons=Depends(common_parameters)):
    return commons
