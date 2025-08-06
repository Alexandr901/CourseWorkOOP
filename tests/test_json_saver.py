import json
import os
import unittest
from pathlib import Path

from src.json_saver import JSONSaver
from src.vacancy import Vacancy


class TestJSONSaver(unittest.TestCase):
    def setUp(self):
        self.filename = "test_vacancies.json"
        self.saver = JSONSaver(self.filename)
        self.vacancy = Vacancy(
            "Test", "http://test.com", {"from": 100}, "Test description"
        )

    def tearDown(self):
        # Clean up test file
        if Path(self.saver.filepath).exists():
            os.remove(self.saver.filepath)

    def test_add_vacancy(self):
        self.saver.add_vacancy(self.vacancy)
        self.assertEqual(self.saver.vacancy_count, 1)

        # Verify file content
        with open(self.saver.filepath, "r") as f:
            data = json.load(f)
            self.assertEqual(len(data), 1)
            self.assertEqual(data[0]["title"], "Test")

    def test_add_duplicate_vacancy(self):
        self.saver.add_vacancy(self.vacancy)
        self.saver.add_vacancy(self.vacancy)  # Duplicate
        self.assertEqual(self.saver.vacancy_count, 1)

    def test_delete_vacancy(self):
        self.saver.add_vacancy(self.vacancy)
        self.saver.delete_vacancy(self.vacancy)
        self.assertEqual(self.saver.vacancy_count, 0)

    def test_get_vacancies(self):
        self.saver.add_vacancy(self.vacancy)
        results = self.saver.get_vacancies({"title": "Test"})
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["title"], "Test")

    def test_vacancy_count(self):
        self.assertEqual(self.saver.vacancy_count, 0)
        self.saver.add_vacancy(self.vacancy)
        self.assertEqual(self.saver.vacancy_count, 1)
