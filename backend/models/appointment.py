from sqlalchemy import Column, Integer, String, Date, Text, DateTime, ForeignKey, func
from database import Base


class Appointment(Base):
    __tablename__ = "appointment"

    id = Column(Integer, primary_key=True, autoincrement=True)
    museum_id = Column(Integer, ForeignKey("museum.id"), nullable=False, comment="所属博物馆ID")
    user_id = Column(Integer, ForeignKey("user.id"), comment="预约用户ID")
    username = Column(String(100), comment="预约用户名")
    visitor_name = Column(String(100), comment="参观人姓名")
    visitor_phone = Column(String(50), comment="联系电话")
    visitor_count = Column(Integer, default=1, comment="参观人数")
    visit_date = Column(Date, comment="参观日期")
    remark = Column(Text, comment="备注")
    status = Column(String(20), default="PENDING", comment="状态: PENDING/APPROVED/REJECTED")
    reviewer_name = Column(String(100), comment="审核人")
    review_remark = Column(Text, comment="审核备注")
    create_time = Column(DateTime, server_default=func.now(), comment="创建时间")
