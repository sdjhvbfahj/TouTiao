from datetime import datetime
from typing import Optional
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import DateTime, func, Index, Integer, String, Enum, ForeignKey

# 定义基类
class Base(DeclarativeBase):
    created_at: Mapped[datetime] = mapped_column(DateTime, insert_default=func.now(), nullable=False, comment="创建时间")

# 定义模型类--用户信息表
class User(Base):
    __tablename__ = "user"
    # 创建索引, 提升查询速度
    __table_args__ = (
        Index("username_UNIQUE", "username"),
        Index("phone_UNIQUE", "phone")
    )
    id: Mapped[int] = mapped_column(Integer, primary_key=True, nullable=False, autoincrement=True, comment="用户ID")
    username: Mapped[str] = mapped_column(String(50), nullable=False, unique=True, comment="用户名")
    password: Mapped[str] = mapped_column(String(255), nullable=False, comment="密码（加密存储）")
    nickname: Mapped[Optional[str]] = mapped_column(String(50), comment="昵称")
    avatar: Mapped[Optional[str]] = mapped_column(String(200),default='https://fastly.jsdelivr.net/npm/@vant/assets/cat.jpeg', comment="头像URL")
    gender: Mapped[Optional[str]] = mapped_column(Enum('male','female','unknown'), default='unknown', comment="性别")
    bio: Mapped[Optional[str]] = mapped_column(String(500), nullable=True, default="这个人很懒, 什么都没留下", comment="个人简介")
    phone: Mapped[Optional[str]] = mapped_column(String(20), unique=True, nullable=True, comment="手机号")
    updated_at: Mapped[datetime] = mapped_column(DateTime, insert_default=func.now(), onupdate=func.now(), nullable=False, comment="更新时间")
    def __repr__(self):
        return f"<User(id={self.id}, username='{self.username}', nickname='{self.nickname}')>"

class UserToken(Base):
    __tablename__ = "user_token"
    __table_args__ = (
        Index("token_UNIQUE", "token"),
        Index("fk_user_token_user_idx", "user_id")
    )
    id: Mapped[int] = mapped_column(Integer, primary_key=True, nullable=False, autoincrement=True, comment="令牌ID")
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey('user.id'), nullable=False, comment="用户ID")
    token: Mapped[str] = mapped_column(String(255), nullable=False, comment="令牌值")
    expires_at: Mapped[datetime] = mapped_column(DateTime, nullable=False, comment="过期时间")
    def __repr__(self):
        return f"<User_Token(id={self.id}, user_id='{self.user_id}', token='{self.token}')>"