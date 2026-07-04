from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, func
from database import Base


class Artifact(Base):
    __tablename__ = "artifact"

    id = Column(Integer, primary_key=True, autoincrement=True)
    museum_id = Column(Integer, ForeignKey("museum.id"), nullable=False, comment="所属博物馆ID")
    name = Column(String(255), nullable=False, comment="文物名称")
    image_url = Column(String(500), comment="文物图片")
    description = Column(Text, comment="文物介绍(MD)")
    era = Column(String(100), comment="所属年代")
    create_time = Column(DateTime, server_default=func.now(), comment="创建时间")
