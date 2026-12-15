from sqlalchemy.ext.asyncio import AsyncSession
from models import news
from sqlalchemy import select

# 查询 news_category 新闻分类表的所有分类
async def get_categories(db: AsyncSession, skip: int = 0, limit: int = 100):
    stmt = select(news.Category).offset(skip).limit(limit)
    result = await db.execute(stmt)
    return result.scalars().all()