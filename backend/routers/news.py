from fastapi import APIRouter

# 创建 APIRouter 实例, prefix设置接口统一前缀, tags设置接口标签
router = APIRouter(prefix="/api/news", tags=["news"])

# 使用router实例替换app实例
# 获取新闻分类接口
@router.get("/categories")
async def get_categories():
    return {"msg":"获取新闻分类成功！"}
