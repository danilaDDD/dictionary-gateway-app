from fastapi import APIRouter, status, Response, Depends

from app.schemas.users.requests import TokensRequest, RefreshTokensRequest
from app.schemas.users.responses import TokensResponse
from app.schemas.users.schemas import Token
from app.security.security import valid_primary_token

auth_router = APIRouter(
    prefix="/tokens",
    tags=["auth"],
)

@auth_router.post("/",
                  responses={
                      status.HTTP_200_OK: {
                          "model": TokensRequest,
                          "description": "Access token generated successfully.",
                      },
                  }
)
async def get_token_access(request: TokensRequest, response: Response,
                           auth = Depends(valid_primary_token)) -> TokensResponse:
    raise NotImplementedError("This endpoint is not implemented yet.")


@auth_router.post("/refresh",
                  responses={
                      status.HTTP_200_OK: {
                          "model": Token,
                          "description": "Tokens refreshed successfully.",
                      },
                  }
)
async def refresh_tokens(request: RefreshTokensRequest,
                         response: Response,
                         auth = Depends(valid_primary_token)) -> Token:
    raise NotImplementedError("This endpoint is not implemented yet.")
