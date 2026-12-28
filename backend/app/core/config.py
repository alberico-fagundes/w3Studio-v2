from pathlib import Path
from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

RAIZ = Path(__file__).resolve().parent.parent.parent.parent

class Configuracao(BaseSettings):
    model_config = SettingsConfigDict(env_file=RAIZ / ".env", extra="ignore")
    DATABASE_URL: SecretStr
    STUDIO_ENGINE_DIR: Path
    COMFYUI_URL: str = "http://127.0.0.1:8188"


settings = Configuracao()

 