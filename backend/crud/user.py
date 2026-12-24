import uuid
from datetime import datetime, timedelta
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from models.user import User, UserToken
from schemas.user import UserAccount
from utils import security

# 根据用户名查询用户
async def get_user_by_username(db: AsyncSession, username: str):
    stmt = select(User).where(User.username == username)
    result = await db.execute(stmt)
    return result.scalar_one_or_none() # 可能会查询不到

# 成功注册用户
async def register_user(db: AsyncSession, user_data: UserAccount):
    hash_password = security.get_hash_password(user_data.password)
    user = User(username=user_data.username, password=hash_password)
    db.add(user)
    await db.commit()
    await db.refresh(user) # 从数据库读回最新的 user
    return user

# 生成 Token
async def create_token(db: AsyncSession, user_id: int):
    # 创建Token -> 判断是否存在Token -> 更新或新增Token
    token = str(uuid.uuid4())
    expires_at = datetime.now() + timedelta(days=7) # timedelta(days=7) 表示7天, 括号内可以加hours,minutes,seconds表示时分秒
    stmt = select(UserToken).where(UserToken.user_id == user_id)
    result = await db.execute(stmt)
    existing_token = result.scalar_one_or_none()
    if not existing_token:
        new_user_token = UserToken(token=token, expires_at=expires_at, user_id=user_id)
        db.add(new_user_token)
    else:
        existing_token.token = token
        existing_token.expires_at = expires_at
    await db.commit()
    return token

