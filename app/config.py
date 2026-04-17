from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False
    )

    app_name: str = "TestWork API"

    database_url: str = "sqlite+aiosqlite:///./testwork.db"

    secret_key: str = "dev_secret_key_change_in_production"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 60

    admin_email: str = "admin@testwork.ru"
    admin_password: str = "AdminPass123!"

settings = Settings()