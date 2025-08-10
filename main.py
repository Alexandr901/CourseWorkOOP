from src.hh_api import HeadHunterAPI
from src.vacancy import Vacancy
from src.json_saver import JSONSaver
from src.utils import filter_vacancies, sort_vacancies, get_top_vacancies, print_vacancies


def user_interaction():
    """
    Основная функция для взаимодействия с пользователем.
    Получает параметры поиска, загружает вакансии, фильтрует и выводит результаты.
    """
    # Инициализация компонентов
    hh_api = HeadHunterAPI()
    saver = JSONSaver()

    # Ввод параметров
    print("=" * 50)
    print("ПОИСК ВАКАНСИЙ НА HEADHUNTER")
    print("=" * 50)
    search_query = input("Введите поисковый запрос (например, 'Python разработчик'): ")
    top_n = int(input("Введите количество вакансий для вывода в топ : "))
    keywords = input("Введите ключевые слова для фильтрации (через пробел): ").split()

    # Получение данных
    print("\nЗагружаем вакансии с hh.ru...")
    raw_vacancies = hh_api.get_vacancies(search_query)
    vacancies = Vacancy.cast_to_object_list(raw_vacancies)

    # Сохранение в файл
    print(f"\nНайдено {len(vacancies)} вакансий.")
    print(f"Сохраняем в файл: {saver.filepath}")

    # Сохраняем все вакансии одной операцией
    saver.add_vacancies(vacancies)

    print(f"Всего вакансий в файле: {saver.vacancy_count}")

    # Фильтрация и сортировка
    filtered = filter_vacancies(vacancies, keywords)
    sorted_vacs = sort_vacancies(filtered)
    top_vacancies = get_top_vacancies(sorted_vacs, top_n)

    # Вывод результатов
    print("\n" + "=" * 50)
    print(f"РЕЗУЛЬТАТЫ ПОИСКА ({len(top_vacancies)} из {len(filtered)} после фильтрации):")
    print("=" * 50)
    if top_vacancies:
        print_vacancies(top_vacancies)
    else:
        print("По вашему запросу вакансий не найдено.")

    print(f"\nДанные сохранены в: {saver.filepath}")
    print(f"Всего вакансий в хранилище: {saver.vacancy_count}")


if __name__ == "__main__":
    user_interaction()
