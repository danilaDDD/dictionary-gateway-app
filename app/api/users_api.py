from app.api.base import BaseApi
from app.schemas.users.requests import CreateUserRequest
from app.schemas.users.responses import CreateUserResponse


class UsersApi(BaseApi):
    async def create_user(self, request: CreateUserRequest) -> CreateUserResponse:
        async with self.session.post(url=self.urls.users(), json=request.model_dump()) as response:
            json = await response.json()
            return CreateUserResponse.model_validate(json)


