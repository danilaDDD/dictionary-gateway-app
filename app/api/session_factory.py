from typing import AsyncContextManager

import aiohttp


def session_factory(**kwargs) -> AsyncContextManager:
    return aiohttp.ClientSession()