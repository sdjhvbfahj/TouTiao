from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

def SET_CROS_CONFIG(app: FastAPI):
    # 设置指定访问的源
    origins = [
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:8000",
        "http://127.0.0.1:8000",
    ]
    app.add_middleware(
        CORSMiddleware,
        allow_origins = origins,      # 允许访问的源,开发环境允许所有源,生产环境需要指定特定源
        allow_credentials = True,     # 允许携带 Cookie
        allow_methods = ["*"],        # 允许所有的请求方法(GET/POST/PUT/DELETE)
        allow_headers = ["*"],        # 允许所有请求头
    )