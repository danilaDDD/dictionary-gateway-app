import pytest
from starlette.testclient import TestClient

from app.api.urls import Urls
from app.services.users_rest_service import UsersRestService


@pytest.mark.asyncio
@pytest.mark.unit
@pytest.mark.mocked
class TestCreateUserRequest:
    @pytest.fixture(scope="function", autouse=True)
    def setup(self, test_client: TestClient, users_rest_service: UsersRestService, urls: Urls):
        self.test_client = test_client
        self.rest_service = users_rest_service
        self.urls = urls

    async def test_with_valid_api_response_should_return_201(self, session_manager):
        async with session_manager.start() as session_m:
            session = session_m._session
            print(session)