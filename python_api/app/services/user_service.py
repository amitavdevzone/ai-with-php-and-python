from typing import Optional

from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from app.core.security import hash_password
from app.jobs.test_job import test_job
from app.models.user import User
from app.schemas.user import UserCreate


class UserService:
    async def create_user(self, db, payload: UserCreate) -> User:
        hashed = hash_password(payload.password)

        user = User(
            name=payload.name,
            email=payload.email,
            password=hashed,
        )

        db.add(user)
        try:
            await db.commit()
            await db.refresh(user)
        except IntegrityError:
            await db.rollback()
            raise HTTPException(status_code=409, detail="Email already registered.")
        except Exception as e:
            await db.rollback()
            raise HTTPException(
                status_code=400, detail=f"Failed to create user: {str(e)}"
            )

        test_job.delay()
        return user

    async def get_user_by_email(self, db, email: str) -> Optional[User]:
        result = await db.execute(select(User).where(User.email == email))
        return result.scalar_one_or_none()

    async def get_user_by_id(self, db, user_id: int) -> Optional[User]:
        result = await db.execute(select(User).where(User.id == user_id))
        return result.scalar_one_or_none()
