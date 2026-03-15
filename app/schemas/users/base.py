from pydantic import BaseModel, Field

from app.schemas.users.schemas import Token


class BaseTokensResponse(BaseModel):
    access_token: Token
    refresh_token: Token

class BaseAuthRequest(BaseModel):
    login: str = Field(..., min_length=3, max_length=50)
    password: str = Field(..., min_length=6, max_length=50)