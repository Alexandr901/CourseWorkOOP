import unittest

from src.utils import filter_vacancies, get_top_vacancies, sort_vacancies
from src.vacancy import Vacancy


class TestHelpers(unittest.TestCase):
    def setUp(self):
        self.vacancies = [
            Vacancy("Python Dev", "url1", {"from": 100}, "Python and Django"),
            Vacancy("Java Dev", "url2", {"from": 120}, "Java and Spring"),
            Vacancy("Fullstack", "url3", {"from": 150}, "Python and JavaScript"),
        ]

    def test_filter_vacancies(self):
        filtered = filter_vacancies(self.vacancies, ["python"])
        self.assertEqual(len(filtered), 2)
        self.assertEqual(filtered[0].title, "Python Dev")

        filtered = filter_vacancies(self.vacancies, [])
        self.assertEqual(len(filtered), 3)

    def test_sort_vacancies(self):
        sorted_vacs = sort_vacancies(self.vacancies)
        self.assertEqual(sorted_vacs[0].title, "Fullstack")
        self.assertEqual(sorted_vacs[1].title, "Java Dev")
        self.assertEqual(sorted_vacs[2].title, "Python Dev")

    def test_empty_vacancies(self):
        self.assertEqual(filter_vacancies([], ["python"]), [])
        self.assertEqual(sort_vacancies([]), [])
        self.assertEqual(get_top_vacancies([], 5), [])
