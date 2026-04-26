from pydantic_settings import BaseSettings
import os

ENV = os.getenv("ENV", "dev")

class Settings(BaseSettings): 
    app_name: str = "Radar API"
    app_port: int = 8000
    debug: bool = True
    env: str = ENV
    
    class Config:
        env_file = f".env.{ENV}"
        
settings = Settings()
if settings.debug:
    print("Running DEV mode")
    
assert settings.app_port > 0, "Invalid port"