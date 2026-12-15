from fastapi import APIRouter, Depends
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
