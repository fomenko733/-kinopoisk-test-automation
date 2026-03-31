from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure


class BasePage:
    """Базовый класс для всех страниц"""

    def __init__(self, driver: WebDriver, url: str = None):
        self.driver = driver
        self.url = url
        self.wait = WebDriverWait(driver, 30)

    @allure.step("Открыть страницу")
    def open(self, url: str = None) -> None:
        """Открыть страницу"""
        target_url = url or self.url
        self.driver.get(target_url)

    @allure.step("Проверить заголовок страницы")
    def check_title(self, expected_title: str) -> bool:
        """Проверить заголовок страницы"""
        return self.driver.title == expected_title

    @allure.step("Найти элемент")
    def find_element(self, locator: tuple) -> any:
        """Найти элемент"""
        return self.wait.until(EC.presence_of_element_located(locator))

    @allure.step("Кликнуть по элементу")
    def click_element(self, locator: tuple) -> None:
        """Кликнуть по элементу"""
        element = self.find_element(locator)
        element.click()

    @allure.step("Ввести текст в поле")
    def input_text(self, locator: tuple, text: str) -> None:
        """Ввести текст в поле"""
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)
