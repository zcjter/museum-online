from typing import List, Optional

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from models.appointment import Appointment
from schemas.appointment import AppointmentCreate, AppointmentReview, AppointmentUpdate


async def get_appointments_by_museum(db: AsyncSession, museum_id: int) -> List[Appointment]:
    result = await db.execute(
        select(Appointment).where(Appointment.museum_id == museum_id).order_by(Appointment.id.desc())
    )
    return list(result.scalars().all())


async def get_all_appointments(db: AsyncSession) -> List[Appointment]:
    result = await db.execute(select(Appointment).order_by(Appointment.id.desc()))
    return list(result.scalars().all())


async def get_pending_appointments(db: AsyncSession) -> List[Appointment]:
    result = await db.execute(
        select(Appointment).where(Appointment.status == "PENDING").order_by(Appointment.id.desc())
    )
    return list(result.scalars().all())


async def get_user_appointments(db: AsyncSession, user_id: int) -> List[Appointment]:
    result = await db.execute(
        select(Appointment).where(Appointment.user_id == user_id).order_by(Appointment.id.desc())
    )
    return list(result.scalars().all())


async def create_appointment(db: AsyncSession, museum_id: int, data: AppointmentCreate) -> Appointment:
    appointment = Appointment(museum_id=museum_id, **data.model_dump())
    db.add(appointment)
    await db.flush()
    await db.refresh(appointment)
    return appointment


async def review_appointment(db: AsyncSession, appointment_id: int, data: AppointmentReview) -> Optional[Appointment]:
    result = await db.execute(select(Appointment).where(Appointment.id == appointment_id))
    appointment = result.scalar_one_or_none()
    if not appointment:
        return None
    appointment.status = data.status
    appointment.reviewer_name = data.reviewer_name
    appointment.review_remark = data.review_remark
    await db.flush()
    await db.refresh(appointment)
    return appointment


async def update_appointment(db: AsyncSession, appointment_id: int, data: AppointmentUpdate) -> Optional[Appointment]:
    result = await db.execute(select(Appointment).where(Appointment.id == appointment_id))
    appointment = result.scalar_one_or_none()
    if not appointment:
        return None
    for key, val in data.model_dump(exclude_unset=True).items():
        setattr(appointment, key, val)
    await db.flush()
    await db.refresh(appointment)
    return appointment


async def delete_appointment(db: AsyncSession, appointment_id: int) -> bool:
    result = await db.execute(select(Appointment).where(Appointment.id == appointment_id))
    appointment = result.scalar_one_or_none()
    if not appointment:
        return False
    await db.delete(appointment)
    await db.flush()
    return True
