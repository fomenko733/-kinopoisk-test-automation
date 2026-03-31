import pytest
import allure
from pages.main_page import MainPage
from pages.film_page import FilmPage
from config.settings import settings


@allure.feature("Поиск фильмов")
@allure.story("Поиск по ID")
@pytest.mark.ui
@pytest.mark.smoke
@pytest.mark.critical
class TestSearchFilm:
    """UI тесты поиска фильмов"""

    @allure.title("Поиск фильма по валидному ID")
    @allure.description("Проверка поиска фильма по известному числовому идентификатору")
    def test_search_film_by_valid_id(self, driver) -> None:
        """Поиск фильма по валидному ID"""
        main_page = MainPage(driver, settings.BASE_URL)
        main_page.open_main_page()
        main_page.search_film(settings.TEST_FILM_ID)

        film_page = FilmPage(driver)
        title = film_page.get_film_title()

        assert settings.TEST_FILM_NAME in title, \
            f"Ожидалось '{settings.TEST_FILM_NAME}', получено '{title}'"

    @allure.title("Поиск фильма по названию")
    @allure.description("Проверка поиска фильма по названию")
    @pytest.mark.ui
    @pytest.mark.regression
    def test_search_film_by_name(self, driver) -> None:
        """Поиск фильма по названию"""
        main_page = MainPage(driver, settings.BASE_URL)
        main_page.open_main_page()
        main_page.search_film(settings.TEST_FILM_NAME)

        film_page = FilmPage(driver)
        title = film_page.get_film_title()

        assert settings.TEST_FILM_NAME in title, \
            f"Ожидалось '{settings.TEST_FILM_NAME}', получено '{title}'"

    @allure.title("Поиск несуществующего фильма")
    @allure.description("Проверка обработки поиска несуществующего ID")
    @pytest.mark.ui
    @pytest.mark.regression
    def test_search_nonexistent_film(self, driver) -> None:
        """Поиск несуществующего фильма"""
        main_page = MainPage(driver, settings.BASE_URL)
        main_page.open_main_page()
        main_page.search_film("999999999")

        # Проверка что страница ошибки или пустой результат
        assert driver.current_url != f"{settings.BASE_URL}/film/999999999/"
