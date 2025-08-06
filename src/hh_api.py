import requests

from src.abstract_api import AbstractAPI


class HeadHunterAPI(AbstractAPI):
    """
    Класс для работы с API HeadHunter.
    Реализует методы для подключения к API и получения вакансий.
    Наследуется от абстрактного класса AbstractAPI.

    Attributes:
        BASE_URL (str): Базовый URL API HeadHunter
        __per_page (int): Количество вакансий на одной странице ответа
    """

    BASE_URL = "https://api.hh.ru/vacancies"

    def __init__(self):
        """Инициализирует экземпляр класса с параметрами по умолчанию."""
        self._HeadHunterAPI__per_page = None
        self.__per_page = 100

    def __connect(self, params: dict) -> dict:
        """
        Приватный метод для подключения к API и выполнения запроса.

        Args:
            params (dict): Параметры запроса

        Returns:
            dict: Ответ API в формате JSON

        Raises:
            RequestException: В случае ошибки сетевого запроса
        """
        response = requests.get(self.BASE_URL, params=params)
        response.raise_for_status()
        return response.json()

    def get_vacancies(self, search_query: str) -> list[dict]:
        """
        Получает вакансии по поисковому запросу с API HeadHunter.

        Args:
            search_query (str): Поисковый запрос (например, "Python разработчик")

        Returns:
            list[dict]: Список вакансий в формате JSON
        """
        params = {"text": search_query, "area": 113, "per_page": self.__per_page}
        try:
            data = self.__connect(params)
            return data.get("items", [])
        except requests.RequestException as e:
            print(f"Ошибка при запросе к API: {e}")
            return []
