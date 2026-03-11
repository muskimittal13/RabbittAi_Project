from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Sales Insight Automator"
    environment: str = "development"
    allowed_origins: str = "http://localhost:5173"

    groq_api_key: str = ""
    resend_api_key: str = ""
    sender_email: str = "onboarding@resend.dev"

    max_file_size_mb: int = 5
    request_timeout_seconds: int = 40

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()