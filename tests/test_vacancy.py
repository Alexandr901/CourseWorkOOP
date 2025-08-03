import unittest

from src.vacancy import Vacancy


class TestVacancy(unittest.TestCase):
    """Тесты для класса Vacancy"""

    def setUp(self):
        """Подготовка тестовых данных"""
        self.v1 = Vacancy(
            "Backend", "http://hh.ru/vacancy1", {"from": 100000}, "Python Django"
        )
        self.v2 = Vacancy(
            "Frontend", "http://hh.ru/vacancy2", {"from": 120000}, "JavaScript React"
        )

    def test_comparison_operators(self):
        """Тестирование операторов сравнения"""
        self.assertTrue(self.v1 < self.v2, "Вакансия 1 должна быть меньше по зарплате")
        self.assertFalse(self.v1 > self.v2, "Вакансия 1 не должна быть больше")
        self.assertTrue(self.v2 > self.v1, "Вакансия 2 должна быть больше")

    def test_salary_validation(self):
        """Тестирование валидации зарплаты"""
        v = Vacancy("No Salary", "http://hh.ru", None, "")
        self.assertEqual(v.salary["from"], 0, "Зарплата по умолчанию должна быть 0")
        self.assertEqual(
            v.salary["currency"],
            "не указана",
            "Валюта по умолчанию должна быть 'не указана'",
        )

    def test_cast_to_objects(self):
        """Тестирование преобразования JSON в объекты"""
        data = [{"name": "Dev", "alternate_url": "url", "salary": None, "snippet": {}}]
        vacancies = Vacancy.cast_to_object_list(data)
        self.assertEqual(len(vacancies), 1, "Должна быть создана 1 вакансия")
        self.assertEqual(vacancies[0].title, "Dev", "Название должно соответствовать")
        self.assertEqual(
            vacancies[0].salary["from"], 0, "Зарплата должна быть по умолчанию"
        )


if __name__ == "__main__":
    unittest.main()
