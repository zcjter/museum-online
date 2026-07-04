from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from database import get_db
from schemas.appointment import (
    AppointmentCreate,
    AppointmentResponse,
    AppointmentReview,
    AppointmentUpdate,
)
from services.appointment_service import (
    create_appointment,
    delete_appointment,
    get_all_appointments,
    get_appointments_by_museum,
    get_pending_appointments,
    get_user_appointments,
    review_appointment,
    update_appointment,
)

router = APIRouter(tags=["预约"])


@router.get("/api/museums/{museum_id}/appointments", response_model_by_alias=True, response_model=list[AppointmentResponse])
async def list_appointments(museum_id: int, db: AsyncSession = Depends(get_db)):
    return await get_appointments_by_museum(db, museum_id)


@router.get("/api/appointments", response_model_by_alias=True, response_model=list[AppointmentResponse])
async def all_appointments(db: AsyncSession = Depends(get_db)):
    return await get_all_appointments(db)


@router.get("/api/appointments/pending", response_model_by_alias=True, response_model=list[AppointmentResponse])
async def pending_appointments(db: AsyncSession = Depends(get_db)):
    return await get_pending_appointments(db)


@router.get("/api/appointments/user/{user_id}", response_model_by_alias=True, response_model=list[AppointmentResponse])
async def user_appointments(user_id: int, db: AsyncSession = Depends(get_db)):
    return await get_user_appointments(db, user_id)


@router.post("/api/museums/{museum_id}/appointments", response_model_by_alias=True, response_model=AppointmentResponse)
async def add_appointment(museum_id: int, data: AppointmentCreate, db: AsyncSession = Depends(get_db)):
    return await create_appointment(db, museum_id, data)


@router.post("/api/appointments/{appointment_id}/review", response_model_by_alias=True, response_model=AppointmentResponse)
async def review(
    appointment_id: int, data: AppointmentReview, db: AsyncSession = Depends(get_db)
):
    appointment = await review_appointment(db, appointment_id, data)
    if not appointment:
        raise HTTPException(status_code=404, detail="预约不存在")
    return appointment


@router.put("/api/appointments/{appointment_id}", response_model_by_alias=True, response_model=AppointmentResponse)
async def edit_appointment(
    appointment_id: int, data: AppointmentUpdate, db: AsyncSession = Depends(get_db)
):
    appointment = await update_appointment(db, appointment_id, data)
    if not appointment:
        raise HTTPException(status_code=404, detail="预约不存在")
    return appointment


@router.delete("/api/appointments/{appointment_id}")
async def remove_appointment(appointment_id: int, db: AsyncSession = Depends(get_db)):
    ok = await delete_appointment(db, appointment_id)
    if not ok:
        raise HTTPException(status_code=404, detail="预约不存在")
    return {"message": "删除成功"}
