import argparse
import json
import logging
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))
from contactcli import (ContactBook, ContactPipeline,  # noqa: E402
                        create_category_filter, create_email_domain_filter,
                        create_name_search, export, setup_logging)
logger = logging.getLogger("contactcli.main")
EXIT_OK, EXIT_FILE, EXIT_DATA = 0, 1, 3  # код 2 выдаёт сам argparse
def build_parser():
    """Создать парсер аргументов."""
    parser = argparse.ArgumentParser(
        description="Система управления контактами")
    parser.add_argument("-i", "--input", required=True,
                        help="входной файл .json или .csv")
    parser.add_argument("-o", "--output", required=True,
                        help="файл результата")
    parser.add_argument("-m", "--mode", required=True,
                        choices=["process", "analyze", "stats"],
                        help="режим работы")
    parser.add_argument("--category", help="фильтр по категории")
    parser.add_argument("--search", help="поиск по имени")
    parser.add_argument("--domain", help="фильтр по домену почты")
    parser.add_argument("-v", "--verbose", action="store_true",
                        help="подробный лог (DEBUG)")
    return parser
def build_filters(args):
    """Собрать фильтры по аргументам."""
    pairs = (
        (args.category, create_category_filter),
        (args.search, create_name_search),
        (args.domain, create_email_domain_filter),
    )
    return [factory(value) for value, factory in pairs if value]
def load_book(path):
    """Выбрать конструктор по расширению файла."""
    loaders = {".json": ContactBook.from_json, ".csv": ContactBook.from_csv}
    suffix = Path(path).suffix.lower()
    if suffix not in loaders:
        raise ValueError("Поддерживаются только файлы .json и .csv")
    return loaders[suffix](path)
def run(args):
    """Выполнить выбранный режим."""
    book = ContactPipeline(build_filters(args)).process(load_book(args.input))
    if args.mode == "process":
        result = book.contacts
    elif args.mode == "analyze":
        result = {
            "found": len(book),
            "by_category": book.group_by_category(),
            "duplicates": book.find_duplicates(),
        }
    else:
        result = book.stats()
    export(result, args.output)
    sys.stdout.write(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    logger.info("Результат сохранён в %s", args.output)
def main(argv=None):
    """Точка входа. Возвращает код выхода."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    args = build_parser().parse_args(argv)
    setup_logging(args.verbose)
    logger.info("Запуск в режиме %s", args.mode)
    try:
        run(args)
    except OSError as error:
        logger.error("Ошибка работы с файлом: %s", error)
        return EXIT_FILE
    except ValueError as error:
        logger.error("Некорректные данные: %s", error)
        return EXIT_DATA
    return EXIT_OK
if __name__ == "__main__":
    sys.exit(main())