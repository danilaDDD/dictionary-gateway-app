import pytest

from settings.settings import load_settings


@pytest.mark.init
def test_load_settings():
    dev_settings = load_settings(env="dev")
    assert dev_settings is not None
    assert len(dev_settings.USERS_BASE_URL) > 0
