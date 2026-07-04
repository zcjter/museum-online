from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, func
from database import Base


class Review(Base):
    __tablename__ = "review"

    id = Column(Integer, primary_key=True, autoincrement=True)
    artifact_id = Column(Integer, ForeignKey("artifact.id"), nullable=False, comment="文物ID")
    user_id = Column(Integer, ForeignKey("user.id"), comment="用户ID")
    username = Column(String(100), comment="用户名")
    content = Column(Text, comment="评价内容")
    rating = Column(Integer, default=5, comment="评分(1-5)")
    create_time = Column(DateTime, server_default=func.now(), comment="创建时间")
