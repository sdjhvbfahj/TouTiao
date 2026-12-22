from fastapi import FastAPI
from routers import news, user
from config import cors_conf

app = FastAPI()

@app.get("/")
def root():
    return {"msg": "hello fastapi"}

# 添加 CROS 中间件, 解决前后端跨域问题
cors_conf.SET_CROS_CONFIG(app)

# 注册路由
app.include_router(news.router)
app.include_router(user.router)

