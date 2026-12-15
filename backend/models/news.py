from datetime import datetime
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import DateTime, Integer, String
from sqlalchemy.sql import func

# 定义基类Base
class Base(DeclarativeBase):
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True, comment="分类ID")
    created_at: Mapped[datetime] = mapped_column(DateTime, insert_default=func.now(), comment="创建时间")
    updated_at: Mapped[datetime] = mapped_column(DateTime, insert_default=func.now(), onupdate=func.now(), comment="更新时间")

# 定义模型类-新闻类型
class Category(Base):
    __tablename__ = "news_category"
    name: Mapped[str] = mapped_column(String, nullable=False, unique=True, comment="分类名称")
    sort_order: Mapped[int] = mapped_column(Integer, nullable=False, default=0, comment="排序")

    # 调试打印 Category 类型数据时, 不再输出内存地址, 而是输出 return 的内容
    def __repr__(self):
        return f"<Category(id={self.id}, name={self.name}, sort_order={self.sort_order}>"