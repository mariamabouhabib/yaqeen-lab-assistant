from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    llm_api_key: SecretStr
    llm_base_url: str
    llm_model: str
    llm_timeout: float = 30
    llm_max_retries: int = 2


settings = Settings()