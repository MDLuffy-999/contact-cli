# contact-cli

Консольная утилита для поиска, фильтрации, анализа и экспорта контактов.

Автор: Мазунин Роман, группа ИТ-4
Репозиторий: https://github.com/MDLuffy-999/contact-cli

## Структура
```
contact-cli/
├── main.py
├── README.md
├── REPORT.md
├── LICENSE
├── requirements.txt
├── .gitignore
├── data/
│   ├── input.json
│   ├── output.json          # создаётся при запуске
│   └── app.log              # создаётся при запуске
├── examples/
│   ├── demo_usage.sh
│   └── profile_report.py
├── src/
│   └── contactcli/
│       ├── __init__.py
│       ├── logger.py
│       ├── factories/
│       │   ├── __init__.py
│       │   └── transformers.py
│       ├── decorators/
│       │   ├── __init__.py
│       │   └── tools.py
│       ├── analyzers/
│       │   ├── __init__.py
│       │   └── analyzer.py
│       └── pipeline/
│           ├── __init__.py
│           └── processor.py
└── tests/
    ├── __init__.py
    ├── conftest.py
    ├── test_factories.py
    ├── test_analyzers.py
    └── test_pipeline.py
```

## Формат входного файла
JSON-список (или CSV с такими же столбцами):
```json
[{"name": "Иван Петров", "phone": "+7-921-123-45-67",
  "email": "ivan@example.com", "category": "работа",
  "added_at": "2026-01-15"}]
```
| Поле | Тип | Значение |
|---|---|---|
| name | строка | Имя и фамилия контакта |
| phone | строка | Номер телефона |
| email | строка | Адрес электронной почты |
| category | строка | Категория (работа, учёба и т. д.) |
| added_at | строка | Дата добавления YYYY-MM-DD |

## Примеры запуска
```bash
python main.py -i data/input.json -o data/output.json -m process --category работа
python main.py -i data/input.json -o data/output.json -m analyze --search "Иван"
python main.py -i data/input.json -o data/output.json -m stats --domain example.com
python main.py -i data/input.json -o data/output.csv -m process -v
```

## Аргументы
| Аргумент | Назначение |
|---|---|
| `-i`, `--input` | входной файл (обязательный) |
| `-o`, `--output` | файл результата (обязательный) |
| `-m`, `--mode` | `process`, `analyze`, `stats` (обязательный) |
| `--category` | фильтр по категории |
| `--search` | поиск по имени |
| `--domain` | фильтр по домену почты |
| `-v`, `--verbose` | подробный лог |
| `-h`, `--help` | справка |

## Обработка ошибок и журнал
Коды выхода: 0 — успех, 1 — ошибка файла, 2 — неверные аргументы, 3 — неверные данные.
Журнал записывается одновременно в консоль и в `data/app.log`. По умолчанию уровень INFO, при `-v` включается DEBUG. WARNING сообщает о повторных попытках чтения файла, ERROR — об ошибках. Файл журнала открывается в режиме добавления.

Примеры проверки ошибок:

```bash
python main.py -i data/no_file.json -o data/test.json -m stats
echo $?

echo "{invalid json}" > data/broken.json
python main.py -i data/broken.json -o data/test.json -m stats
echo $?

echo "text" > data/data.txt
python main.py -i data/data.txt -o data/test.json -m stats
echo $?

python main.py -i data/input.json -o data/test.json -m checkout
echo $?
```

Ожидаемые коды: 1, 3, 3 и 2.

## Тестирование

```bash
python -m pytest tests/ -v
python -m coverage run --source=src,main -m pytest tests/
python -m coverage report -m
python -m coverage html
```

## Профилирование

```bash
python examples/profile_report.py
```
Скрипт выполняет `cProfile` (топ-5 функций), `timeit` для двух фильтров, сравнивает время трёх режимов и показывает ускорение поиска дубликатов после оптимизации с O(n²) до O(n).

## Отчёт

В `REPORT.md` находятся все обязательные разделы: описание предметной области, архитектура, результаты тестирования и профилирования, выводы.

## Лицензия

MIT. Логи, выходные файлы, виртуальное окружение, кэш и результаты coverage исключены из Git через `.gitignore`.
