from unittest.mock import MagicMock, patch

import pytest
import requests

from src.hh_api import HeadHunterAPI


class TestHeadHunterAPI:
    """Тесты для класса HeadHunterAPI."""

    @pytest.fixture
    def api(self):
        """Фикстура для создания экземпляра API."""
        return HeadHunterAPI()

    def test_initialization(self, api):
        """Тестирование инициализации класса."""
        assert hasattr(api, "_HeadHunterAPI__per_page")
        assert api._HeadHunterAPI__per_page == 100

    @patch("requests.get")
    def test_successful_get_vacancies(self, mock_get, api):
        """
        Тест успешного получения вакансий.
        Проверяет корректность параметров запроса и обработку ответа.
        """
        # Подготавливаем мок-ответ
        mock_response = MagicMock()
        mock_response.json.return_value = {"items": [{"id": "1"}, {"id": "2"}]}
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response

        # Вызываем тестируемый метод
        result = api.get_vacancies("python developer")

        # Проверяем вызовы
        mock_get.assert_called_once_with(
            "https://api.hh.ru/vacancies",
            params={"text": "python developer", "area": 113, "per_page": 100},
        )
        assert result == [{"id": "1"}, {"id": "2"}]

    @patch("requests.get")
    def test_empty_items_response(self, mock_get, api):
        """
        Тест обработки ответа с пустым списком вакансий.
        Проверяет возврат пустого списка при отсутствии ключа 'items'.
        """
        # Мок ответа без ключа 'items'
        mock_response = MagicMock()
        mock_response.json.return_value = {}
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response

        result = api.get_vacancies("non-existent vacancy")
        assert result == []

    @patch("requests.get")
    def test_request_exception_handling(self, mock_get, api, capsys):
        """
        Тест обработки исключения при сетевом запросе.
        Проверяет возврат пустого списка и вывод ошибки.
        """
        # Мокируем исключение при запросе
        mock_get.side_effect = requests.RequestException("Connection error")

        result = api.get_vacancies("test")

        # Проверяем результат и вывод
        assert result == []
        captured = capsys.readouterr()
        assert "Ошибка при запросе к API: Connection error" in captured.out

    @patch("requests.get")
    def test_different_search_query(self, mock_get, api):
        """Тест обработки разных поисковых запросов."""
        mock_response = MagicMock()
        mock_response.json.return_value = {"items": []}
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response

        queries = ["python", "java", "data scientist"]
        for query in queries:
            api.get_vacancies(query)
            mock_get.assert_called_with(
                "https://api.hh.ru/vacancies",
                params={"text": query, "area": 113, "per_page": 100},
            )
