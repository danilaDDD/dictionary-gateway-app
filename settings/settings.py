import os
from functools import lru_cache
from typing import Optional

from dotenv import dotenv_values
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict
from starlette.requests import Request

from settings.path import get_env_file_path


class Settings(BaseSettings):
    USERS_BASE_URL: str

    model_config = SettingsConfigDict(
        env_file_encoding = 'utf-8',
        env_file=get_env_file_path(env=os.getenv("ENV", "dev"))
    )

def load_settings(env: str = None) -> Settings:
    return Settings()

def get_settings(request: Request):
    return request.app.state.settings