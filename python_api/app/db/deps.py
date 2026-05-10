from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import AsyncSessionLocal
from app.services.chat_service import ChatService
from app.services.llm.base import LLMServiceBase
from app.services.llm.openrouter import OpenRouterLLMService


async def get_db():
    async with AsyncSessionLocal() as session:
        yield session


def get_llm_service() -> LLMServiceBase:
    return OpenRouterLLMService()


def get_chat_service(
    llm: LLMServiceBase = Depends(get_llm_service),
    db: AsyncSession = Depends(get_db),
) -> ChatService:
    return ChatService(llm=llm, db=db)
