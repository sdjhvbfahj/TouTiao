from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from config import db_conf
from crud import news

# 创建 APIRouter 实例, prefix设置接口统一前缀, tags设置接口标签
router = APIRouter(prefix="/api/news", tags=["news"])

# 接口实现流程
# 1.模块化路由 -> API接口规范文档
# 2.定义模型类 -> 数据库表
# 3.在 curd 文件夹中创建文件, 封装操作数据库的方法
# 4.在路由处理函数中调用 crud 封装好的方法, 响应结果

# 使用router实例替换app实例
# 获取新闻分类接口: skip-跳过的记录数,默认为0 limit-返回的记录数,默认为100
@router.get("/categories")
async def get_categories(db: AsyncSession = Depends(db_conf.get_database), skip: int = 0, limit: int = 100):
    categories = await news.get_categories(db, skip, limit)
    return {
        "code": 200,
        "message": "success",
        "data": categories
    }

# 获取新闻列表: categoryId-分类ID, page-页码,默认为1, pageSize-每页显示的新闻数量,最大为100,默认为10
@router.get("/list")
async def get_news_list(
        # alias别名: 前端所传递的字段, 方便后端命名规范
        category_id: int = Query(..., alias="categoryId"),
        page: int = Query(1, ge=1),
        page_size: int = Query(10, ge=1, le=100),
        db: AsyncSession = Depends(db_conf.get_database)
):
    list = await news.get_news_list(db, category_id, page, page_size)
    total = await news.get_news_count(db, category_id)
    # 判断是否有更多新闻, 跳过的数量+新展示的数量 < 总数
    hasMore = True if page * page_size < total else False
    return {
        "code": 200,
        "message": "success",
        "data": {
            "list": list,
            "total": total,
            "hasMore": hasMore
        }
    }

# 获取新闻详情: 新闻详情 + 浏览量+1 + 相关推荐
@router.get("/detail")
async def get_news_detail(news_id: int = Query(..., alias="id"), db: AsyncSession = Depends(db_conf.get_database)):
    # 返回新闻详情
    news_detail = await news.get_news_detail(db, news_id)
    if not news_detail:
        raise HTTPException(status_code=404, detail="新闻不存在")
    # 浏览量+1
    await news.news_views_add(db, news_id)
    # 返回推荐新闻
    relatedNews = await news.get_related_news(db, news_detail.id, news_detail.category_id)
    return {
        "code": 200,
        "message": "success",
        "data": {
            "id": news_detail.id,
            "title": news_detail.title,
            "content": news_detail.content,
            "image": news_detail.image,
            "author": news_detail.author,
            "publishTime": news_detail.publish_time,
            "categoryId": news_detail.category_id,
            "views": news_detail.views,
            "relatedNews": relatedNews
        }
    }
