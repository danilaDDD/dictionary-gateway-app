from contextlib import asynccontextmanager
from typing import Any, AsyncGenerator

import aiohttp
from fastapi import Depends

from app.api.session_factory import session_factory
from app.api.urls import Urls, get_urls
from app.api.users_api import UsersApi

"""
@session_factory for mocked
"""
class SessionManager:
    def __init__(self, urls: Urls, session_factory=None):
        self._urls = urls
        self._session = None
        self._session_factory = session_factory

    @asynccontextmanager
    async def start(self, **kwargs) -> AsyncGenerator["SessionManager", Any]:
        async with self._session_factory(**kwargs) as session:
            self._session = session
            yield self

    @property
    def users(self) -> UsersApi:
        return UsersApi(self._session, self._urls)

def get_session_manager(urls = Depends(get_urls)) -> SessionManager:
    return SessionManager(urls, session_factory=session_factory)



