from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    APP_NAME: str = "RBAC in FastAPI"
    DATABASE_URL: str = "sqlite:///./rbac_app.db"
    
    model_config = SettingsConfigDict(env_file=".env", extra = "ignore")
    

settings = Settings()