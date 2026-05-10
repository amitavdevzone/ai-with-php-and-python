from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.deps import get_db
from app.schemas.common import error_response
from app.schemas.user import UserCreate, UserResponse
from app.services.user_service import UserService

router = APIRouter(prefix="/users", tags=["users"])


@router.post(
    "/",
    response_model=UserResponse,
    responses={
        409: error_response("Email already registered"),
        400: error_response("Failed to create user"),
    },
)
async def create_user(
    payload: UserCreate,
    db: AsyncSession = Depends(get_db),
    service: UserService = Depends(UserService),
):
    user = await service.create_user(db, payload)
    return user
