from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, func
from database import Base


class News(Base):
    __tablename__ = "news"

    id = Column(Integer, primary_key=True, autoincrement=True)
    museum_id = Column(Integer, ForeignKey("museum.id"), nullable=False, comment="所属博物馆ID")
    title = Column(String(255), nullable=False, comment="资讯标题")
    content = Column(Text, comment="资讯内容")
    category = Column(String(50), default="NEWS", comment="分类: NEWS/NOTICE/EVENT")
    create_time = Column(DateTime, server_default=func.now(), comment="创建时间")
