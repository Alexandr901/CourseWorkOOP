from abc import ABC, abstractmethod


class AbstractAPI(ABC):
    """
    Абстрактный класс для работы с API сервисов вакансий.
    Определяет обязательные методы, которые должны быть реализованы в дочерних классах.
    """

    @abstractmethod
    def get_vacancies(self, search_query: str) -> list[dict]:
        """
        Абстрактный метод для получения вакансий по поисковому запросу.

        Args:
            search_query (str): Поисковый запрос для фильтрации вакансий

        Returns:
            list[dict]: Список вакансий в формате JSON
        """
        pass
