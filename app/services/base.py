from app.api.session_manager import SessionManager


class BaseRestService:
    def __init__(self, session_manager: SessionManager):
        self._session_manager = session_manager
