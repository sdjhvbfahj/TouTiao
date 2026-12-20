from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession

ASYNC_DATABASE_URL = "mysql+aiomysql://root:danyue050617@localhost:3306/news_app?charset=utf8"

# 使用create_async_engine创建数据库引擎
async_engine = create_async_engine(
    ASYNC_DATABASE_URL,         # 连接数据库的URL地址
    echo = True,                # 输出SQL日志
    pool_size = 10,             # 连接池活跃连接数量设置为10
    max_overflow = 20,          # 连接池运去允许额外最大连接数为20
)

# 使用async_sessionmaker创建数据库会话
AsyncSessionLocal = async_sessionmaker(
    bind = async_engine,        # 绑定数据库引擎
    class_ = AsyncSession,      # 指定会话类
    expire_on_commit = False,   # 会话提交后不过期, 不会重新查询数据库
)

# 创建依赖项
async def get_database():
    async with AsyncSessionLocal() as session:
        try:
            yield session       # 返回数据库会话给路由处理函数
            await session.commit() # 提交事务
        except Exception:
            await session.rollback() # 有异常, 回滚
            raise # 重新抛出异常, 防止异常被吞掉
        finally:
            await session.close() # 关闭会话
