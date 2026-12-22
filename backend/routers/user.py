from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from starlette import status
from config.db_conf import get_database
from schemas.user import UserAccount
from crud import user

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
  return {
    "code": 200,
    "message": "注册成功",
    "data": {
      "token": token,
      "userInfo": {
        "id": the_user.id,
        "username": the_user.username,
        "bio": the_user.bio,
        "avatar": the_user.avatar
      }
    }
  }