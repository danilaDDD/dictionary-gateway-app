from aiohttp import ClientSession
from mock import AsyncMock


class SessionFactoryMock:
    session = AsyncMock(spec=ClientSession)

    async def __aenter__(self):
        return self.session

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.session.close()
