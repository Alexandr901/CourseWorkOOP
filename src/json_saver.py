import json
from pathlib import Path
from src.abstract_saver import AbstractSaver


class JSONSaver(AbstractSaver):
    """
    Класс для сохранения вакансий в JSON-файл в директории data.
    Реализует операции добавления, поиска и удаления вакансий.
    Данные добавляются в файл, а не перезаписываются.
    """

    def __init__(self, filename: str = "vacancies.json"):
        """
        Инициализирует экземпляр класса.
        Создает директорию data, если она не существует.
        Создает файл, если он не существует.

        Args:
            filename (str): Имя файла для хранения данных
        """
        # Создаем директорию data, если ее нет
        self.__data_dir = Path("data")
        self.__data_dir.mkdir(exist_ok=True)

        # Полный путь к файлу
        self.__filepath = self.__data_dir / filename

        # Создаем файл, если не существует
        if not self.__filepath.exists():
            with open(self.__filepath, 'w') as f:
                json.dump([], f)

    def __read_file(self) -> list:
        """
        Приватный метод для чтения данных из файла.
        """
        try:
            with open(self.__filepath, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []
        except Exception as e:
            print(f"Ошибка при чтении файла: {e}")
            return []

    def __write_file(self, data: list) -> None:
        """
        Приватный метод для записи данных в файл.
        """
        try:
            with open(self.__filepath, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=4, ensure_ascii=False)
        except Exception as e:
            print(f"Ошибка при записи в файл: {e}")

    def add_vacancy(self, vacancy) -> None:
        """
        Добавляет вакансию в файл, если она отсутствует.
        Сохраняет существующие данные и добавляет новые.

        Args:
            vacancy (Vacancy): Объект вакансии для добавления
        """
        # Читаем существующие данные
        existing_data = self.__read_file()

        # Создаем словарь для новой вакансии
        vacancy_data = {
            "title": vacancy.title,
            "url": vacancy.url,
            "salary": vacancy.salary,
            "description": vacancy.description
        }

        # Проверяем, есть ли уже такая вакансия (по URL)
        is_duplicate = any(
            item["url"] == vacancy.url
            for item in existing_data
        )

        # Если это новая вакансия, добавляем ее
        if not is_duplicate:
            existing_data.append(vacancy_data)
            self.__write_file(existing_data)

    def add_vacancies(self, vacancies: list) -> None:
        """
        Добавляет список вакансий в файл.
        Сохраняет существующие данные и добавляет новые.

        Args:
            vacancies (list): Список объектов Vacancy
        """
        # Читаем существующие данные
        existing_data = self.__read_file()

        # Получаем существующие URL для проверки дубликатов
        existing_urls = {item["url"] for item in existing_data}

        # Добавляем только новые вакансии
        for vacancy in vacancies:
            if vacancy.url not in existing_urls:
                vacancy_data = {
                    "title": vacancy.title,
                    "url": vacancy.url,
                    "salary": vacancy.salary,
                    "description": vacancy.description
                }
                existing_data.append(vacancy_data)
                existing_urls.add(vacancy.url)  # Обновляем набор URL

        # Записываем обновленные данные
        self.__write_file(existing_data)

    def get_vacancies(self, criteria: dict) -> list:
        """
        Ищет вакансии, соответствующие критериям.

        Args:
            criteria (dict): Критерии поиска (ключ: значение)

        Returns:
            list: Найденные вакансии
        """
        data = self.__read_file()
        filtered = []
        for item in data:
            match = True
            for key, value in criteria.items():
                if key == "salary":
                    # Поиск по минимальной зарплате
                    if value > 0 and item["salary"]["from"] < value:
                        match = False
                elif key == "description":
                    # Поиск по ключевым словам в описании
                    if value.lower() not in item["description"].lower():
                        match = False
                else:
                    # Поиск по другим полям
                    if value.lower() not in item[key].lower():
                        match = False
            if match:
                filtered.append(item)
        return filtered

    def delete_vacancy(self, vacancy) -> None:
        """
        Удаляет вакансию из файла по URL.

        Args:
            vacancy (Vacancy): Объект вакансии для удаления
        """
        data = self.__read_file()
        updated_data = [item for item in data if item["url"] != vacancy.url]
        self.__write_file(updated_data)

    @property
    def filepath(self):
        """Возвращает путь к файлу данных."""
        return str(self.__filepath)

    @property
    def vacancy_count(self):
        """Возвращает количество вакансий в файле."""
        return len(self.__read_file())
