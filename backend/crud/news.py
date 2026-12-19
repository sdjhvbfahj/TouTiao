from sqlalchemy.ext.asyncio import AsyncSession
from models import news
from sqlalchemy import select, func


# 查询 news_category 新闻分类表的所有分类
async def get_categories(db: AsyncSession, skip: int = 0, limit: int = 100):
    stmt = select(news.Category).offset(skip).limit(limit)
    result = await db.execute(stmt)
    return result.scalars().all()

# 查询 news 新闻特定分类ID列表
async def get_news_list(
        db: AsyncSession,
        category_id: int,
        page: int = 1,
        page_size: int = 10,
):
    # 获取特定页数的新闻列表
    skip = (page - 1) * page_size
    stmt = select(news.News).where(news.News.category_id == category_id).offset(skip).limit(page_size)
    result = await db.execute(stmt)
    return result.scalars().all()

# 查询 news 新闻列表特定分类ID总数
async def get_news_count(db: AsyncSession, category_id: int):
    stmt = select(func.count(news.News.id)).where(news.News.category_id == category_id)
    result = await db.execute(stmt)
    return result.scalar_one() # 结果只能是一个数据, 否则报错
