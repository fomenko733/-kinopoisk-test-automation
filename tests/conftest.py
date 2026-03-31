import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from config.settings import settings
from typing import Generator


@pytest.fixture(scope="function")
def driver() -> Generator:
    """Фикстура для создания WebDriver"""
    chrome_options = Options()

    if settings.HEADLESS:
        chrome_options.add_argument("--headless")

    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--window-size=1920,1080")

    driver = webdriver.Chrome(options=chrome_options)
    driver.implicitly_wait(settings.IMPLICIT_WAIT)
    driver.set_page_load_timeout(settings.PAGE_LOAD_TIMEOUT)

    yield driver

    driver.quit()


@pytest.fixture(scope="session")
def api_client() -> Generator:
    """Фикстура для API клиента"""
    from api.base_api import BaseAPI
    api = BaseAPI()
    yield api
