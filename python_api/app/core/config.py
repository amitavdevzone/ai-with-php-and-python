from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str
    app_debug: bool
    app_env: str
    jwt_secret_key: str
    jwt_algorithm: str = "HS256"
    jwt_access_token_expire_minutes: int = 60
    database_url: str
    redis_url: str
    openrouter_api_key: str
    openrouter_model: str = "openai/gpt-4o-mini"
    langfuse_public_key: str
    langfuse_secret_key: str
    langfuse_host: str = "http://localhost:3000"
    chat_history_max_tokens: int = 4000

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()
