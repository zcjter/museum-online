from sqlalchemy import Column, Integer, String, Text, DateTime, func
from database import Base


class Museum(Base):
    __tablename__ = "museum"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(255), nullable=False, comment="博物馆名称")
    location = Column(String(500), comment="所在地")
    image_url = Column(String(500), comment="封面图片")
    description = Column(Text, comment="介绍(MD格式)")
    opening_hours = Column(String(255), comment="开放时间")
    contact_phone = Column(String(50), comment="联系电话")
    create_time = Column(DateTime, server_default=func.now(), comment="创建时间")
