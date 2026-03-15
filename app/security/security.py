from fastapi import Security, Depends
from fastapi.security import APIKeyHeader

api_key_header = APIKeyHeader(name="X-API-KEY", auto_error=True)

async def valid_primary_token(api_key: str = Security(api_key_header)
                              ) -> str:
    raise NotImplementedError("not Implemented")
    return api_key