from aiohttp import ClientSession

from app.api.urls import Urls


class BaseApi:
    def __init__(self, session: ClientSession, urls: Urls):
        self.session = session
        self.urls = urls