from datetime import datetime
from typing import Optional
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import DateTime, Integer, String, Text, ForeignKey, Index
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

# 定义模型类-新闻列表
class News(Base):
    __tablename__ = "news"
    # 创建索引, 增加查询速度
    __table_args__ = (
        Index('fk_news_category_idx', 'category_id'), # 高频查询场景
        Index('idx_publish_time', 'publish_time') # 按发布时间排序
    )
    title: Mapped[int] = mapped_column(Integer, nullable=False, comment="新闻标题")
    # Optional表示类型可以是str, 也可以是空值
    description: Mapped[Optional[str]] = mapped_column(String(500), comment="新闻简介")
    content: Mapped[str] = mapped_column(Text, nullable=False, comment="新闻内容")
    image: Mapped[Optional[str]] = mapped_column(String(255), comment="封面图片URL")
    author: Mapped[Optional[str]] = mapped_column(String(50), comment="作者")
    # ForeignKey外键约束, 两个表的id进行关联, 数据库增面保证不能存一个不存在的ID
    category_id: Mapped[int] = mapped_column(Integer, ForeignKey('news_caterogy.id'), nullable=False, comment="分类ID")
    views: Mapped[int] = mapped_column(Integer, default=0, comment="浏览量")
    publish_time: Mapped[datetime] = mapped_column(DateTime, insert_default=func.now(), comment="发布时间")
    def __repr__(self):
        return f"<News(id={self.id}, title={self.title}, views={self.views})>"
