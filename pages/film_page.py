from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import allure


class FilmPage(BasePage):
    """Страница фильма"""

    # Локаторы
    FILM_TITLE = (By.CSS_SELECTOR, "h1[data-qa='film-name']")
    FILM_YEAR = (By.CSS_SELECTOR, "span[data-qa='film-year']")
    FAVORITE_BUTTON = (
        By.CSS_SELECTOR,
        "button[data-qa='button-add-to-favorites']")

    @allure.step("Получить название фильма")
    def get_film_title(self) -> str:
        """Получить название фильма"""
        return self.find_element(self.FILM_TITLE).text

    @allure.step("Получить год выпуска фильма")
    def get_film_year(self) -> str:
        """Получить год выпуска"""
        return self.find_element(self.FILM_YEAR).text

    @allure.step("Добавить фильм в избранное")
    def add_to_favorites(self) -> None:
        """Добавить в избранное"""
        self.click_element(self.FAVORITE_BUTTON)
