from abc import ABC, abstractmethod


class AbstractSaver(ABC):
    """
    Абстрактный класс для работы с хранилищами данных.
    Определяет интерфейс для операций с вакансиями в хранилище.
    """

    @abstractmethod
    def add_vacancy(self, vacancy) -> None:
        """
        Добавляет вакансию в хранилище.

        Args:
            vacancy (Vacancy): Объект вакансии для добавления
        """
        pass

    @abstractmethod
    def get_vacancies(self, criteria: dict) -> list:
        """
        Возвращает вакансии, соответствующие критериям поиска.

        Args:
            criteria (dict): Словарь критериев поиска

        Returns:
            list: Список найденных вакансий
        """
        pass

    @abstractmethod
    def delete_vacancy(self, vacancy) -> None:
        """
        Удаляет вакансию из хранилища.

        Args:
            vacancy (Vacancy): Объект вакансии для удаления
        """
        pass
