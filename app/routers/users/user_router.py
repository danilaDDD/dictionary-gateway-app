from fastapi import APIRouter, Response, Depends
from starlette import status

from app.schemas.users.requests import CreateUserRequest, PutUserRequest
from app.schemas.users.responses import CreateUserResponse, UserResponseEntity
from app.security.security import valid_primary_token
from app.services.users_rest_service import get_users_rest_service, UsersRestService

user_router = APIRouter(
    prefix="/users",
    tags=["users"],
)
@user_router.post("/",
                  responses={
                        status.HTTP_201_CREATED: {
                            "model": CreateUserResponse,
                            "description": "User created successfully.",
                        },
                }
)
async def create_user(request_body: CreateUserRequest,
                      response: Response,
                      auth = Depends(valid_primary_token),
                      rest_service: UsersRestService = Depends(get_users_rest_service)) -> CreateUserResponse:
    return await rest_service.create_user(request_body)


@user_router.put("/{id}/",
                 responses={
                     status.HTTP_200_OK: {
                         "model": UserResponseEntity,
                         "description": "User update successfully."
                     }
                 })
async def edit_user(request: PutUserRequest, id: int,
                    auth = Depends(valid_primary_token)) -> UserResponseEntity:

    raise NotImplementedError("This endpoint is not implemented yet.")


@user_router.get("/{id}/",
                 responses={
                     status.HTTP_200_OK: {
                         "model": UserResponseEntity,
                         "description": "User retrieved successfully."
                     }
                 })
async def get_user(id: int,
                   auth = Depends(valid_primary_token)) -> UserResponseEntity:
    raise NotImplementedError("This endpoint is not implemented yet.")


@user_router.get("/",
                 responses={
                     status.HTTP_200_OK: {
                         "model": list[UserResponseEntity],
                         "description": "Users retrieved successfully."
                     }
                 })
async def get_all_users(auth = Depends(valid_primary_token)) -> list[UserResponseEntity]:
    raise NotImplementedError("This endpoint is not implemented yet.")


