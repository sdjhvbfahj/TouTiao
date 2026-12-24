from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from starlette import status
from config.db_conf import get_database
from schemas.user import UserAccount, UserAuthResponse, UserInfoResponse
from crud import user
from utils.response import success_response

# 创建 user 路由
router = APIRouter(prefix="/api/user", tags=["user"])

# 用户注册路由
@router.post("/register")
async def user_register(user_data: UserAccount, db: AsyncSession = Depends(get_database)):
  exciting_user = await user.get_user_by_username(db, user_data.username)
  if exciting_user:
    raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="用户已经存在！")
  the_user = await user.register_user(db, user_data)
  token = await user.create_token(db, the_user.id)
  register_data = UserAuthResponse(token=token, userInfo=UserInfoResponse.model_validate(the_user))
  return success_response(message="注册成功", data=register_data)
