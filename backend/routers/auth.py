from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.ext.asyncio import AsyncSession

from database import get_db
from schemas.user import (
    LoginResponse,
    UserLogin,
    UserRegister,
    UserResponse,
)
from services.auth_service import (
    authenticate_user,
    create_access_token,
    decode_access_token,
    get_user_by_id,
    register_user,
)

router = APIRouter(prefix="/api", tags=["认证"])
security = HTTPBearer(auto_error=False)


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: AsyncSession = Depends(get_db),
) -> UserResponse:
    if not credentials:
        raise HTTPException(status_code=401, detail="未登录")
    payload = decode_access_token(credentials.credentials)
    if not payload:
        raise HTTPException(status_code=401, detail="无效的令牌")
    user = await get_user_by_id(db, int(payload.get("sub")))
    if not user:
        raise HTTPException(status_code=401, detail="用户不存在")
    return UserResponse.model_validate(user)


@router.post("/login", response_model_by_alias=True, response_model=LoginResponse)
async def login(data: UserLogin, db: AsyncSession = Depends(get_db)):
    user = await authenticate_user(db, data)
    if not user:
        return LoginResponse(success=False, message="用户名或密码错误")
    token = create_access_token({"sub": str(user.id), "role": user.role})
    return LoginResponse(
        success=True,
        user=UserResponse.model_validate(user),
        access_token=token,
    )


@router.post("/register", response_model_by_alias=True, response_model=LoginResponse)
async def register(data: UserRegister, db: AsyncSession = Depends(get_db)):
    try:
        user = await register_user(db, data)
        return LoginResponse(success=True, user=UserResponse.model_validate(user))
    except ValueError as e:
        return LoginResponse(success=False, message=str(e))
