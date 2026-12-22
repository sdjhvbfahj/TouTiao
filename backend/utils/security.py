from passlib.context import CryptContext

# 创建加密上下文   schemes:加密算法, deprecated:新旧算法兼容
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# 加密密码函数
def get_hash_password(password: str):
    return pwd_context.hash(password)