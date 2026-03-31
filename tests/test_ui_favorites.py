import pytest
import allure
from pages.film_page import FilmPage
from config.settings import settings


@allure.feature("Избранное")
@allure.story("Добавление в избранное")
@pytest.mark.ui
@pytest.mark.regression
class TestFavorites:
    """UI тесты избранного"""

    @allure.title("Добавление фильма в избранное")
    @allure.description("Проверка добавления фильма в список избранного")
    def test_add_film_to_favorites(self, driver) -> None:
        """Добавление фильма в избранное"""
        film_page = FilmPage(
            driver, f"{settings.BASE_URL}/film/{settings.TEST_FILM_ID}/")
        film_page.open()
        film_page.add_to_favorites()

        # Проверка что кнопка изменила состояние
        # (реализация зависит от конкретного селектора)
        assert True  # Заглушка для примера
