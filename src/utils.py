from typing import List
from src.vacancy import Vacancy


def filter_vacancies(vacancies: List[Vacancy], keywords: List[str]) -> List[Vacancy]:
    """
    Фильтрует вакансии по ключевым словам в описании.

    Args:
        vacancies (List[Vacancy]): Список вакансий для фильтрации
        keywords (List[str]): Список ключевых слов

    Returns:
        List[Vacancy]: Отфильтрованный список вакансий
    """
    if not keywords:
        return vacancies

    return [
        v for v in vacancies
        if any(
            kw.lower() in (v.description or "").lower()
            for kw in keywords
        )
    ]


def sort_vacancies(vacancies: List[Vacancy]) -> List[Vacancy]:
    """
    Сортирует вакансии по убыванию зарплаты.

    Args:
        vacancies (List[Vacancy]): Список вакансий для сортировки

    Returns:
        List[Vacancy]: Отсортированный список
    """
    return sorted(vacancies, reverse=True)


def get_top_vacancies(vacancies: List[Vacancy], n: int) -> List[Vacancy]:
    """
    Возвращает топ N вакансий из списка.

    Args:
        vacancies (List[Vacancy]): Список вакансий
        n (int): Количество вакансий для возврата

    Returns:
        List[Vacancy]: Топ N вакансий
    """
    return vacancies[:n] if n > 0 else []


def print_vacancies(vacancies: List[Vacancy]) -> None:
    """
    Выводит вакансии в удобочитаемом формате.

    Args:
        vacancies (List[Vacancy]): Список вакансий для вывода
    """
    for i, v in enumerate(vacancies, 1):
        salary_from = v.salary["from"] if v.salary["from"] != 0 else "не указано"
        salary_to = v.salary["to"] if v.salary["to"] != 0 else "не указано"
        currency = v.salary['currency']

        print(f"{i}. {v.title}")
        print(f"   Зарплата: {salary_from} - {salary_to} {currency}")
        print(f"   Описание: {v.description[:100]}{'...' if len(v.description) > 100 else ''}")
        print(f"   Ссылка: {v.url}\n")
