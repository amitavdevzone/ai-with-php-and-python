from collections.abc import Callable

from langchain_core.messages import BaseMessage
from langchain_openrouter import ChatOpenRouter
from langfuse import Langfuse
from langfuse.langchain import CallbackHandler

from app.core.config import settings
from app.services.llm.base import LLMServiceBase


class OpenRouterLLMService(LLMServiceBase):
    def __init__(self) -> None:
        Langfuse(
            public_key=settings.langfuse_public_key,
            secret_key=settings.langfuse_secret_key,
            host=settings.langfuse_host,
        )
        self._model = ChatOpenRouter(
            model=settings.openrouter_model,
            api_key=settings.openrouter_api_key,
            callbacks=[CallbackHandler()],
        )

    async def chat(self, messages: list[BaseMessage]) -> str:
        response = await self._model.ainvoke(messages)
        return response.content

    def get_token_counter(self) -> Callable:
        def count_tokens(messages: list) -> int:
            return sum(len(m.content) // 4 for m in messages)

        return count_tokens

    def get_llm_instance(self) -> ChatOpenRouter:
        return self._model
