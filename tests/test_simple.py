import pytest
from config.settings import settings


@pytest.mark.smoke
@pytest.mark.api
def test_settings_loaded():
    """Проверка что настройки загружаются из .env"""
    assert settings.BASE_URL is not None, "BASE_URL не настроен"
    assert settings.API_KEY != "", "API ключ не настроен в .env"
    assert settings.TEST_FILM_ID == "414", "TEST_FILM_ID не совпадает"
