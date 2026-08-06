from pathlib import Path
from pydantic_settings import BaseSettings

BASE_DIR = Path(__file__).resolve().parent.parent
ENV_FILE = BASE_DIR / ".env"

class settings(BaseSettings):
    APP_NAME: str
    APP_VERSION: str
    API_KEY: str
    file_allowed_extention:list
    file_max_size:int
    file_chunksize:int
    model_config = {
        "env_file": str(ENV_FILE)
    }


def get_Settings():
    return settings()