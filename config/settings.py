# config/settings.py
import os
from dotenv import load_dotenv

load_dotenv()  # Загружает переменные из .env файла


class Settings:
    # URL
    BASE_URL = os.getenv("KINOPOISK_BASE_URL", "https://www.kinopoisk.ru")
    API_BASE_URL = os.getenv("KINOPOISK_API_URL",
                             "https://kinopoiskapiunofficial.tech/api/v2.2")

    # API Key (никогда не коммитить в репозиторий!)
    API_KEY = os.getenv("KINOPOISK_API_KEY", "")

    # Тестовые данные
    TEST_FILM_ID = os.getenv("TEST_FILM_ID", "414")  # Фильм "Брат"
    TEST_FILM_NAME = os.getenv("TEST_FILM_NAME", "Брат")
    TEST_FILM_YEAR = os.getenv("TEST_FILM_YEAR", "1997")

    # Браузер
    BROWSER = os.getenv("BROWSER", "chrome")
    HEADLESS = os.getenv("HEADLESS", "true").lower() == "true"

    # Таймауты
    IMPLICIT_WAIT = int(os.getenv("IMPLICIT_WAIT", "30"))
    PAGE_LOAD_TIMEOUT = int(os.getenv("PAGE_LOAD_TIMEOUT", "30"))


settings = Settings()
