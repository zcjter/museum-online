from sqlalchemy import Column, Integer, String, DateTime, func
from database import Base


class User(Base):
    __tablename__ = "user"

    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String(100), unique=True, nullable=False, comment="用户名")
    nickname = Column(String(100), comment="昵称")
    password = Column(String(255), nullable=False, comment="密码(加密)")
    role = Column(String(20), default="USER", comment="角色: USER/ADMIN")
    create_time = Column(DateTime, server_default=func.now(), comment="创建时间")
