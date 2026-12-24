from fastapi.encoders import jsonable_encoder
from starlette.responses import JSONResponse

# 设置统一返回值格式
def success_response(message:str ="success", data = None):
    content = {
        "code": 200,
        "message": message,
        "data": data
    }
    # 把任何 FastAPI, Pydantic, ORM 对象都要正常响应为->code, message, data
    return JSONResponse(content=jsonable_encoder(content))
