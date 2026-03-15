from pydantic import BaseModel, ConfigDict

from app.schemas.users.base import BaseTokensResponse


class TokensResponse(BaseTokensResponse):
    pass

class BaseUserResponse(BaseModel):
    id: int
    login: str
    first_name: str
    last_name: str
    second_name: str

    model_config = ConfigDict(
        from_attributes=True,
        validate_assignment=True
    )


class CreateUserResponse(BaseUserResponse, BaseTokensResponse):
    pass


class UserResponseEntity(BaseUserResponse):
    pass