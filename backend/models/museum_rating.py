from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, func
from database import Base


class MuseumRating(Base):
    __tablename__ = "museum_rating"

    id = Column(Integer, primary_key=True, autoincrement=True)
    museum_id = Column(Integer, ForeignKey("museum.id"), nullable=False, comment="博物馆ID")
    user_id = Column(Integer, ForeignKey("user.id"), comment="用户ID")
    username = Column(String(100), comment="用户名")
    rating = Column(Integer, default=5, comment="评分(1-5)")
    comment = Column(Text, comment="评价内容")
    create_time = Column(DateTime, server_default=func.now(), comment="创建时间")
