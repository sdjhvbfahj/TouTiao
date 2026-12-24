from typing import Optional
from pydantic import BaseModel, Field, ConfigDict

class UserAccount(BaseModel):
    username: str
    password: str

# 基础类(可编辑字段) + Info类
class UserInfoBase(BaseModel):
    # 用户信息基础数据模型
    nickname: Optional[str] = Field(None, max_length=50, description="昵称")
    avatar: Optional[str] = Field(None, max_length=255, description="头像URL")
    gender: Optional[str] = Field(None, max_length=10, description="性别")
    bio: Optional[str] = Field(None, max_length=500, description="个人简介")

# 定义user_info类型
class UserInfoResponse(UserInfoBase):
    id: int
    username: str
    # 模型类配置
    model_config = ConfigDict(
        from_attributes = True # 允许从 ORM 对象属性中取值
    )

# 定义 register 接口返回的data数据类型
class UserAuthResponse(BaseModel):
    token: str
    user_info:UserInfoResponse = Field(..., alias="userInfo")
    # 模型类配置
    model_config = ConfigDict(
        populate_by_name = True, # alias 字段兼容
        from_attributes = True # 允许从 ORM 对象属性中取值
    )