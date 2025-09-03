from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # Provide safe local defaults for dev/test; override via env in Docker/prod
    secret_key: str = "dev-secret-key-change-me"
    access_token_expire_minutes: int = 60
    database_url: str = "sqlite:///./local.db"
    redis_url: str = "redis://localhost:6379/0"
    openai_api_key: str | None = None

    class Config:
        env_file = ".env"
        env_prefix = ""


settings = Settings()


