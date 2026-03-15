from fastapi import Depends

from app.api.session_manager import get_session_manager
from app.schemas.users.requests import CreateUserRequest
from app.schemas.users.responses import CreateUserResponse
from app.services.base import BaseRestService


class UsersRestService(BaseRestService):
    async def create_user(self, request: CreateUserRequest) -> CreateUserResponse:
        async with self._session_manager.start() as session:
            return await session.users.create_user(request)


def get_users_rest_service(session_manager=Depends(get_session_manager)) -> UsersRestService:
    return UsersRestService(session_manager)
