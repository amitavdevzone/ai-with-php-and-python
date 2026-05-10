from fastapi import FastAPI

from app.core.logger import logger
from app.routers import auth, chat, user

app = FastAPI(
    title="Python Chatbot",
    description="A simple chatbot built with FastAPI and Python",
    version="0.1.0",
)


@app.on_event("startup")
async def startup():
    logger.info("Starting up the Fasti API 🚀...")


app.include_router(user.router)
app.include_router(auth.router)
app.include_router(chat.router)


@app.get("/")
def root():
    return {"message": "FastAPI + uv is running 🚀"}
