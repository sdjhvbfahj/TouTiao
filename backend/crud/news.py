from sqlalchemy.ext.asyncio import AsyncSession
from models.news import News, Category
from sqlalchemy import select, func, Update


# 查询 news_category 新闻分类表的所有分类
async def get_categories(db: AsyncSession, skip: int = 0, limit: int = 100):
    stmt = select(Category).offset(skip).limit(limit)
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
    stmt = select(News).where(News.category_id == category_id).offset(skip).limit(page_size)
    result = await db.execute(stmt)
    return result.scalars().all()

# 查询 news 新闻列表特定分类ID总数
async def get_news_count(db: AsyncSession, category_id: int):
    stmt = select(func.count(News.id)).where(News.category_id == category_id)
    result = await db.execute(stmt)
    return result.scalar_one() # 结果只能是一个数据, 否则报错

# 根据新闻id查询 news 新闻详情
async def get_news_detail(db: AsyncSession, id: int):
    stmt = select(News).where(News.id == id)
    result = await db.execute(stmt)
    return result.scalar_one_or_none()

# news 新闻详情浏览量+1操作
async def news_views_add(db: AsyncSession, id: int):
    stmt = Update(News).where(News.id == id).values(views = News.views + 1)
    result = await db.execute(stmt)
    await db.commit()
    return result.rowcount > 0

# news 获取同类推荐新闻: 查询同分类id的数据, 去除该条新闻
async def get_related_news(db: AsyncSession, news_id: int, category_id: int, limit: int = 5):
    stmt = (select(News)
            .where(News.category_id == category_id, News.id != news_id)
            .order_by(News.views.desc(), News.publish_time.desc()) # order_by 排序, desc()是降序
            .limit(limit)) # 限制条数为 limit 条
    result = await db.execute(stmt)
    related_news = result.scalars().all() # 获取推荐的新闻
    # 采用 列表推导式 : 返回我们想要的字段
    return [{
        "id": news.id,
        "title": news.title,
        "content": news.content,
        "image": news.image,
        "author": news.author,
        "publishTime": news.publish_time,
        "categoryId": news.category_id,
        "views": news.views,
    } for news in related_news]
