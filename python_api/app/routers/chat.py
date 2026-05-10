import json

from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.tools import tool

from app.core.security import decode_access_token
from app.db.deps import get_chat_service, get_llm_service
from app.schemas.chat import ChatRequest, ChatResponse
from app.services.chat_service import ChatService
from app.services.llm.base import LLMServiceBase

router = APIRouter(prefix="/chat", tags=["chat"])
security = HTTPBearer()


@router.post("", response_model=ChatResponse)
async def get_chat(
    payload: ChatRequest,
    chat_service: ChatService = Depends(get_chat_service),
    token: HTTPAuthorizationCredentials = Depends(security),
):
    token_data = decode_access_token(token.credentials)
    user_id = int(token_data.get("sub"))

    try:
        reply, conversation_id = await chat_service.chat(
            message=payload.message,
            user_id=user_id,
            conversation_id=payload.conversation_id,
        )
    except LookupError:
        raise HTTPException(status_code=404, detail="Conversation not found")

    return ChatResponse(reply=reply, conversation_id=conversation_id)


@tool(
    description="""
    This tool will return the details of a user account 
    It will give the following details: name, plan, status, and expires_at. 
    This will needs a user id to be passed in as an input.
    """
)
def account_status_tool(user_id: str) -> str:
    # read the accounts.json file
    with open("accounts.json", "r") as file:
        accounts = json.load(file)

    user = next((u for u in accounts["users"] if u["id"] == user_id), None)
    if not user:
        return "User not found"

    return f"User {user['name']} is on the {user['plan']} plan. \
             Status: {user['status']}. \
             Expires: {user['expires_at']}"


@router.post("/tutorial")
async def chat_for_tutorial(
    payload: ChatRequest,
    llm_service: LLMServiceBase = Depends(get_llm_service),
):
    from langchain.agents import create_agent

    llm = llm_service.get_llm_instance()
    agent = create_agent(llm, tools=[account_status_tool])
    messages = [
        SystemMessage(
            content="""
        You are a support agent for a software company.
        If you are asked for something related to account 
        status, not able to access account, or anything 
        related to accounts, you should use the 
        AccountStatusTool to get the information 
        and see if you are able to help the user.
        """
        ),
        HumanMessage(content=payload.message),
    ]
    response = agent.invoke({"messages": messages})
    return {"reply": response["messages"][-1].content}
