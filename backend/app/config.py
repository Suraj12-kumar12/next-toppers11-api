from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "Next Toppers API"
    api_prefix: str = "/api/v1"
    environment: str = "development"
    firebase_project_id: str | None = None
    firebase_service_account_json: str | None = None
    next_toppers_api_base_url: str | None = None
    next_toppers_api_token: str | None = None
    integration_enabled: bool = False
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
