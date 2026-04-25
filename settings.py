from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    PADDLE_API_SECRET_KEY: str
    PRICE_ID: str

    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()
