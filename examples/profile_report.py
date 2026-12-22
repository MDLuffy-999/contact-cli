import cProfile
import pstats
import sys
import timeit
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from contactcli import (ContactBook, ContactPipeline,  # noqa: E402
                        create_category_filter, create_name_search)
def make_contacts(size):
    """Сгенерировать тестовые контакты."""
    return [
        {"name": f"Контакт {i % (size // 2)}", "phone": str(i),
         "email": f"user{i}@example.com",
         "category": ("работа", "учёба", "дом")[i % 3],
         "added_at": "2026-01-01"}
        for i in range(size)
    ]
def slow_duplicates(contacts):
    """Наивный поиск дубликатов за O(n^2) (для сравнения)."""
    names = [c["name"] for c in contacts]
    return [n for i, n in enumerate(names) if n in names[:i]]
def run_modes(book):
    """Выполнить все три режима."""
    result = ContactPipeline([create_category_filter("работа")])(book)
    result.group_by_category()
    result.find_duplicates()
    result.stats()
def main():
    """Вывести результаты профилирования."""
    data = make_contacts(5000)
    book = ContactBook(data)
    profiler = cProfile.Profile()
    profiler.runcall(run_modes, book)
    pstats.Stats(profiler).sort_stats("cumulative").print_stats(5)
    by_category = create_category_filter("работа")
    by_name = create_name_search("1")
    cases = {
        "category_filter": (lambda: by_category(data), 1000),
        "name_search": (lambda: by_name(data), 1000),
        "mode process": (lambda: ContactPipeline()(book), 20),
        "mode analyze": (
            lambda: (book.group_by_category(), book.find_duplicates()), 20),
        "mode stats": (book.stats, 20),
        "duplicates O(n^2)": (lambda: slow_duplicates(data), 1),
        "duplicates O(n)": (book.find_duplicates, 1),
    }
    for name, (func, number) in cases.items():
        total = timeit.timeit(func, number=number)
        print(f"{name:20} {number:5} вызовов: {total:.4f} с, "
              f"один: {total / number * 1000:.3f} мс")
if __name__ == "__main__":
    main()