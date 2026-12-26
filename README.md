# contact-cli

Консольная утилита для поиска, фильтрации, анализа и экспорта контактов.

Автор: Мазунин Роман, группа ИТ-4
Репозиторий: https://github.com/MDLuffy-999/contact-cli

## Структура
- `main.py` — CLI
- `src/contactcli/` — фабрики, декораторы, ContactBook, конвейер, логгер
- `tests/` — тесты
- `data/` — входные данные
- `examples/` — примеры запуска и профилирование

## Формат входного файла
JSON-список (или CSV с такими же столбцами):
```json
[{"name": "Иван Петров", "phone": "+7-921-123-45-67",
  "email": "ivan@example.com", "category": "работа",
  "added_at": "2026-01-15"}]
```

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

Коды выхода: 0 — успех, 1 — ошибка файла, 2 — неверные аргументы, 3 — неверные данные.

## Тесты и профилирование
```bash
pip install -r requirements.txt
python -m pytest tests/ -v
coverage run --source=src,main -m pytest tests/
coverage report
python examples/profile_report.py
```