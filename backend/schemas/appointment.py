from datetime import date, datetime
from typing import Optional

from schemas.base import CamelModel


class AppointmentBase(CamelModel):
    visitor_name: str
    visitor_phone: str
    visitor_count: int = 1
    visit_date: date
    remark: Optional[str] = None


class AppointmentCreate(AppointmentBase):
    username: Optional[str] = None
    user_id: Optional[int] = None


class AppointmentUpdate(CamelModel):
    visitor_name: Optional[str] = None
    visitor_phone: Optional[str] = None
    visitor_count: Optional[int] = None
    visit_date: Optional[date] = None
    remark: Optional[str] = None


class AppointmentReview(CamelModel):
    status: str  # APPROVED / REJECTED
    review_remark: Optional[str] = None
    reviewer_name: Optional[str] = None


class AppointmentResponse(AppointmentBase):
    id: int
    museum_id: int
    user_id: Optional[int] = None
    username: Optional[str] = None
    status: str = "PENDING"
    reviewer_name: Optional[str] = None
    review_remark: Optional[str] = None
    create_time: Optional[datetime] = None
