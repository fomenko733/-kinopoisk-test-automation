# pages/main_page.py
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import allure


class MainPage(BasePage):  # ← Класс должен называться именно MainPage!
    """Страница главной Кинопоиска"""

    URL = "https://www.kinopoisk.ru/"

    # Локаторы
    SEARCH_INPUT = (By.CSS_SELECTOR, "input[type='search']")
    SEARCH_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")

    @allure.step("Открыть главную страницу")
    def open_main_page(self) -> None:
        """Открыть главную страницу"""
        self.open(self.URL)

    @allure.step("Ввести поисковый запрос: {query}")
    def search_film(self, query: str) -> None:
        """Поиск фильма"""
        self.input_text(self.SEARCH_INPUT, query)
        self.click_element(self.SEARCH_BUTTON)
