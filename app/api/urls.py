from fastapi import Depends
from starlette.requests import Request

from settings.settings import Settings, get_settings


class Urls:
    def __init__(self, settings: Settings):
        self._users_base_url = settings.USERS_BASE_URL

    def users(self) -> str:
        return self._users_base_url + "/users/"

    def user_detail(self, id: int) -> str:
        return "%s/users/%d/" % (self._users_base_url, id)

def get_urls(settings = Depends(get_settings)):
    return Urls(settings)