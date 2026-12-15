from fastapi import FastAPI
from routers import news

app = FastAPI()

@app.get("/")
def root():
    return {"msg": "hello fastapi"}

# 注册新闻路由
app.include_router(news.router)
