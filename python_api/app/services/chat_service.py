from typing import Optional
from uuid import UUID

from langchain_core.messages import AIMessage, BaseMessage, HumanMessage, trim_messages
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.models.chat_message import ChatMessage
from app.models.conversation import Conversation
from app.services.llm.base import LLMServiceBase


class ChatService:
    def __init__(self, llm: LLMServiceBase, db: AsyncSession):
        self._llm = llm
        self._db = db

    async def chat(
        self, message: str, user_id: int, conversation_id: Optional[UUID] = None
    ) -> tuple[str, UUID]:
        conversation_id = await self._get_or_create_conversation(
            user_id, conversation_id
        )
        history = await self._load_history(conversation_id)
        trimmed = trim_messages(
            history,
            max_tokens=settings.chat_history_max_tokens,
            token_counter=self._llm.get_token_counter(),
            strategy="last",
            include_system=True,
        )
        messages = trimmed + [HumanMessage(content=message)]
        reply = await self._llm.chat(messages)
        await self._save_messages(conversation_id, message, reply)
        return reply, conversation_id

    async def _get_or_create_conversation(
        self, user_id: int, conversation_id: Optional[UUID] = None
    ) -> UUID:
        if conversation_id is not None:
            result = await self._db.execute(
                select(Conversation).where(
                    Conversation.id == conversation_id,
                    Conversation.user_id == user_id,
                )
            )
            conversation = result.scalar_one_or_none()
            if conversation is None:
                raise LookupError("Conversation not found")
            return conversation.id

        conversation = Conversation(user_id=user_id)
        self._db.add(conversation)
        await self._db.flush()
        return conversation.id

    async def _load_history(self, conversation_id: UUID) -> list[BaseMessage]:
        result = await self._db.execute(
            select(ChatMessage)
            .where(ChatMessage.conversation_id == conversation_id)
            .order_by(ChatMessage.created_at.asc())
        )
        return [
            HumanMessage(content=row.content)
            if row.role == "human"
            else AIMessage(content=row.content)
            for row in result.scalars().all()
        ]

    async def _save_messages(
        self, conversation_id: UUID, human_content: str, ai_content: str
    ) -> None:
        self._db.add(
            ChatMessage(
                conversation_id=conversation_id, role="human", content=human_content
            )
        )
        self._db.add(
            ChatMessage(conversation_id=conversation_id, role="ai", content=ai_content)
        )
        await self._db.commit()
