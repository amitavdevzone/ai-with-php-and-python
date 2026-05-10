from abc import ABC, abstractmethod
from collections.abc import Callable

from langchain_core.language_models import BaseChatModel
from langchain_core.messages import BaseMessage


class LLMServiceBase(ABC):
    @abstractmethod
    async def chat(self, messages: list[BaseMessage]) -> str: ...

    @abstractmethod
    def get_token_counter(self) -> Callable: ...

    @abstractmethod
    def get_llm_instance(self) -> BaseChatModel: ...
