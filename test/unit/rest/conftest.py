from typing import Callable, AsyncContextManager, Any, Generator

import pytest
from starlette.testclient import TestClient

from app.api.session_manager import SessionManager
from app.api.urls import Urls
from app.main import app
from app.services.users_rest_service import UsersRestService
from test.unit.rest.mocks import SessionFactoryMock


@pytest.fixture(scope="module")
def urls(settings) -> Urls:
    return Urls(settings)

@pytest.fixture(scope="module")
def test_client() -> Generator[TestClient, Any, None]:
    with TestClient(app) as client:
        yield client

@pytest.fixture(scope="function")
def session_factory() -> Callable[..., AsyncContextManager]:
    return lambda : SessionFactoryMock()

@pytest.fixture(scope="function")
def session_manager(urls, session_factory) -> SessionManager:
    return SessionManager(urls, session_factory=session_factory)

@pytest.fixture(scope="function")
def users_rest_service(session_manager) -> UsersRestService:
    return UsersRestService(session_manager)
