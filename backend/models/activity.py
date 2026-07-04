from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Date, func
from database import Base


class Activity(Base):
    __tablename__ = "activity"

    id = Column(Integer, primary_key=True, autoincrement=True)
    museum_id = Column(Integer, ForeignKey("museum.id"), nullable=False, comment="所属博物馆ID")
    title = Column(String(255), nullable=False, comment="活动标题")
    image_url = Column(String(500), comment="活动图片")
    content = Column(Text, comment="活动内容(MD)")
    start_time = Column(Date, comment="开始时间")
    end_time = Column(Date, comment="结束时间")
    create_time = Column(DateTime, server_default=func.now(), comment="创建时间")
