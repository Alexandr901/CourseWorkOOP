class Vacancy:
    """
    Класс для представления вакансии.
    Реализует методы сравнения вакансий по зарплате и валидацию данных.

    Attributes:
        __title (str): Название вакансии
        __url (str): Ссылка на вакансию
        __salary (dict): Информация о зарплате (from, to, currency)
        __description (str): Описание вакансии или требования

    Methods:
        __validate_salary: Приватный метод валидации данных о зарплате
        __lt__, __le__, __gt__, __ge__: Методы сравнения вакансий по зарплате
        cast_to_object_list: Классовый метод для преобразования JSON в объекты
    """

    __slots__ = ("__title", "__url", "__salary", "__description")

    def __init__(self, title: str, url: str, salary: dict, description: str):
        """
        Инициализирует объект вакансии.

        Args:
            title (str): Название вакансии
            url (str): Ссылка на вакансию
            salary (dict): Информация о зарплате
            description (str): Описание или требования
        """
        self.__title = title
        self.__url = url
        self.__salary = self.__validate_salary(salary)
        self.__description = description or ""

    def __validate_salary(self, salary: dict) -> dict:
        """
        Валидирует и нормализует данные о зарплате.
        Если зарплата не указана, возвращает значения по умолчанию.

        Args:
            salary (dict): Словарь с данными о зарплате

        Returns:
            dict: Нормализованные данные о зарплате
        """
        if not salary:
            return {"from": 0, "to": 0, "currency": "не указана"}

        return {
            "from": salary.get("from") or 0,
            "to": salary.get("to") or 0,
            "currency": salary.get("currency", "не указана"),
        }

    def __repr__(self):
        """Строковое представление объекта для отладки."""
        return f"Vacancy({self.__title}, {self.__salary})"

    def __lt__(self, other):
        """Сравнение вакансий по минимальной зарплате (меньше)."""
        return self.__salary["from"] < other.salary["from"]

    def __le__(self, other):
        """Сравнение вакансий по минимальной зарплате (меньше или равно)."""
        return self.__salary["from"] <= other.salary["from"]

    def __gt__(self, other):
        """Сравнение вакансий по минимальной зарплате (больше)."""
        return self.__salary["from"] > other.salary["from"]

    def __ge__(self, other):
        """Сравнение вакансий по минимальной зарплате (больше или равно)."""
        return self.__salary["from"] >= other.salary["from"]

    @property
    def title(self):
        """Возвращает название вакансии."""
        return self.__title

    @property
    def url(self):
        """Возвращает URL вакансии."""
        return self.__url

    @property
    def salary(self):
        """Возвращает информацию о зарплате."""
        return self.__salary

    @property
    def description(self):
        """Возвращает описание вакансии."""
        return self.__description

    @classmethod
    def cast_to_object_list(cls, data: list[dict]) -> list:
        """
        Преобразует список словарей (JSON) в список объектов Vacancy.

        Args:
            data (list[dict]): Список вакансий в формате JSON

        Returns:
            list[Vacancy]: Список объектов вакансий
        """
        vacancies = []
        for item in data:
            vacancy = cls(
                title=item.get("name", ""),
                url=item.get("alternate_url", ""),
                salary=item.get("salary"),
                description=item.get("snippet", {}).get("requirement", ""),
            )
            vacancies.append(vacancy)
        return vacancies
