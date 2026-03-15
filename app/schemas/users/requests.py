from pydantic import BaseModel, Field

from app.schemas.users.base import BaseAuthRequest


class TokensRequest(BaseAuthRequest):
    pass


class RefreshTokensRequest(BaseModel):
    refresh_token: str


class CreateUserRequest(BaseAuthRequest):
    first_name: str = Field(..., min_length=3, max_length=50)
    last_name: str = Field(..., min_length=3, max_length=50)
    second_name: str = Field(..., min_length=3, max_length=50)


class PutUserRequest(BaseModel):
    login: str = Field(default=None, min_length=3, max_length=50,)
    first_name: str = Field(default=None, min_length=3, max_length=50)
    last_name: str = Field(default=None, min_length=3, max_length=50)
    second_name: str = Field(default=None, min_length=3, max_length=50)