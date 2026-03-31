import requests
import allure
from typing import Dict, Optional
from config.settings import settings


class BaseAPI:
    """Базовый класс для API запросов"""

    def __init__(self):
        self.base_url = settings.API_BASE_URL
        self.api_key = settings.API_KEY
        self.session = requests.Session()
        self.session.headers.update({
            "X-API-KEY": self.api_key,
            "Content-Type": "application/json"
        })

    @allure.step("Выполнить GET запрос")
    def get(
            self,
            endpoint: str,
            params: Optional[Dict] = None) -> requests.Response:
        """Выполнить GET запрос"""
        url = f"{self.base_url}{endpoint}"
        response = self.session.get(url, params=params)
        return response

    @allure.step("Выполнить POST запрос")
    def post(
            self,
            endpoint: str,
            data: Optional[Dict] = None) -> requests.Response:
        """Выполнить POST запрос"""
        url = f"{self.base_url}{endpoint}"
        response = self.session.post(url, json=data)
        return response

    @allure.step("Проверить статус код: {expected_status}")
    def check_status_code(
            self,
            response: requests.Response,
            expected_status: int) -> bool:
        """Проверить статус код"""
        return response.status_code == expected_status
