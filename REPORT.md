# Итоговый проект: Contact CLI

Разработка профессиональной консольной утилиты
Курс «Программирование на Python»

## 1. Титульная часть

| Поле | Значение |
|---|---|
| Название проекта | Contact CLI (`contact-cli`) |
| Предметная область | Система управления контактами, вариант 6 |
| Автор | Мазунин Роман Алексеевич |
| Группа | ИТ-3,4-2026 |
| Репозиторий | https://github.com/ВАШ_ЛОГИН/contact-cli |
| Версия | 1.0.0 |

## 2. Описание предметной области

### 2.1. Что делает проект

Contact CLI — консольная утилита для работы со списком контактов. Она загружает контакты из JSON или CSV, позволяет отобрать записи по категории, части имени и домену электронной почты, сортирует их по имени, находит дубликаты, группирует контакты по категориям и считает статистику по доменам почты. Результаты записываются в JSON (в режиме process также в CSV), что позволяет использовать их дальше.

### 2.2. Какие данные обрабатываются

| Поле | Тип | Описание |
|---|---|---|
| name | строка | Имя и фамилия контакта |
| phone | строка | Номер телефона |
| email | строка | Адрес электронной почты |
| category | строка | Категория (работа, учёба и т. д.) |
| added_at | строка | Дата добавления YYYY-MM-DD |

Все поля обязательны и должны быть строками. Основной формат JSON позволяет хранить список структурированных записей с несколькими именованными полями. CSV поддерживает табличные данные и выгрузки из электронных таблиц.

### 2.3. Пример входного файла

```json
[
  {"name": "Иван Петров", "phone": "+7-921-123-45-67", "email": "ivan@example.com", "category": "работа", "added_at": "2026-01-15"},
  {"name": "Мария Сидорова", "phone": "+7-911-987-65-43", "email": "maria@gmail.com", "category": "учёба", "added_at": "2026-02-20"}
]
```

## 3. Архитектура проекта

### 3.1. Структура каталогов

```
contact-cli/
├── README.md
├── REPORT.md
├── LICENSE
├── requirements.txt
├── .gitignore
├── main.py
├── data/
│   └── input.json
├── src/contactcli/
│   ├── __init__.py
│   ├── logger.py
│   ├── factories/
│   │   ├── __init__.py
│   │   └── transformers.py
│   ├── decorators/
│   │   ├── __init__.py
│   │   └── tools.py
│   ├── analyzers/
│   │   ├── __init__.py
│   │   └── analyzer.py
│   └── pipeline/
│       ├── __init__.py
│       └── processor.py
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_factories.py
│   ├── test_analyzers.py
│   └── test_pipeline.py
└── examples/
    ├── demo_usage.sh
    └── profile_report.py
```

Файлы `data/output.*` и `data/app.log` создаются при запуске и исключены из Git через `.gitignore`.

### 3.2. Модули

| Модуль | Назначение | Лабораторная работа |
|---|---|:---:|
| factories | Замыкания для фильтрации контактов | ЛР 8 |
| decorators | Логирование, подсчёт вызовов, повтор и замер времени | ЛР 8 |
| analyzers | ContactBook, магические методы, класс-методы | ЛР 7, 9 |
| pipeline | Конвейер обработки и экспорт результата | ЛР 8 |
| main.py | argparse, pathlib, коды завершения | ЛР 10 |
| logger.py | logging с выводом в консоль и файл | ЛР 11 |
| examples/profile_report.py | cProfile и timeit | ЛР 11 |
| tests | Юнит-тестирование и coverage | ЛР 12 |

### 3.3. Реализованные компоненты

Фабрики-замыкания:
- `create_category_filter(category)` — отбор по категории без учёта регистра.
- `create_name_search(query)` — поиск по части имени.
- `create_email_domain_filter(domain)` — отбор по домену электронной почты.
- `create_pipeline(filters)` — последовательное применение фильтров.

Декораторы:
- `@log_calls` — регистрация вызова и завершения функции.
- `@count_calls` — хранение счётчика вызовов в атрибуте `calls`.
- `@retry(times=3)` — повторная попытка при временной ошибке чтения файла.
- `@measure_time` — измерение длительности вызова через `perf_counter` (новый декоратор).

Класс-методы:
- `ContactBook.from_json(path)` и `ContactBook.from_csv(path)` — альтернативные конструкторы с `@classmethod` и `cls(...)`.

Магические методы:
- `ContactBook`: `__len__` — количество контактов, `__str__` — описание, `__call__` — применение фильтра и получение новой книги, `__iter__` — выдача копий контактов.
- `ContactPipeline`: `__len__` — количество фильтров, `__str__`, `__iter__` — перебор результата, `__call__` — запуск обработки.

Инкапсуляция обеспечена хранением списка в `_contacts` и выдачей копий через свойство `contacts`.

Дополнительные методы `ContactBook`: `find_duplicates()` — контакты с одинаковым именем, `group_by_category()`, `count_domains()`, `stats()`.

`ContactPipeline.process()` применяет фильтры и сортирует контакты по имени.

Логирование: `setup_logging()` пишет в консоль (INFO, при `-v` DEBUG) и в `data/app.log` (всегда DEBUG) в режиме добавления.

### 3.4. Аргументы CLI

| Аргумент | Короткий | Тип | Назначение |
|---|:---:|---|---|
| `--input` | `-i` | str | Входной JSON/CSV |
| `--output` | `-o` | str | Выходной JSON (для process также CSV) |
| `--mode` | `-m` | str | process / analyze / stats |
| `--verbose` | `-v` | флаг | Уровень DEBUG |
| `--category` | — | str | Категория |
| `--search` | — | str | Часть имени |
| `--domain` | — | str | Домен электронной почты |
| `--help` | `-h` | флаг | Справка |

Режимы: `process` — фильтрация и сортировка по имени; `analyze` — число найденных контактов, группировка по категориям и дубликаты; `stats` — общее число контактов, количество по категориям и по доменам.
Коды завершения: 0 — успех, 1 — ошибка работы с файлом, 2 — неверные аргументы, 3 — некорректные данные.

## 4. Результаты тестирования

### 4.1. Сводка и среда

Среда измерений: [ЗАПОЛНИТЬ: Windows, версия Python — команда `python --version`].

| Показатель | Значение |
|---|:---:|
| Всего тестов | 24 |
| Пройдено | 24 |
| Провалено | 0 |
| Покрытие кода | 98% |

### 4.2. Вывод pytest

Команда: `python -m pytest tests/ -v`

```
tests/test_analyzers.py::test_magic_methods PASSED                                                                                                  [  4%]
tests/test_analyzers.py::test_from_json PASSED                                                                                                      [  8%]
tests/test_analyzers.py::test_from_csv PASSED                                                                                                       [ 12%]
tests/test_analyzers.py::test_duplicates PASSED                                                                                                     [ 16%]
tests/test_analyzers.py::test_stats PASSED                                                                                                          [ 20%]
tests/test_analyzers.py::test_empty_book PASSED                                                                                                     [ 25%]
tests/test_analyzers.py::test_missing_field PASSED                                                                                                  [ 29%]
tests/test_analyzers.py::test_missing_file PASSED                                                                                                   [ 33%]
tests/test_factories.py::test_category_filter PASSED                                                                                                [ 37%]
tests/test_factories.py::test_name_search PASSED                                                                                                    [ 41%]
tests/test_factories.py::test_domain_filter PASSED                                                                                                  [ 45%]
tests/test_factories.py::test_pipeline_combines_filters PASSED                                                                                      [ 50%]
tests/test_factories.py::test_empty_input PASSED                                                                                                    [ 54%]
tests/test_factories.py::test_count_calls PASSED                                                                                                    [ 58%]
tests/test_factories.py::test_retry_succeeds_after_error PASSED                                                                                     [ 62%]
tests/test_factories.py::test_retry_gives_up PASSED                                                                                                 [ 66%]
tests/test_pipeline.py::test_pipeline_sorts PASSED                                                                                                  [ 70%]
tests/test_pipeline.py::test_export_csv PASSED                                                                                                      [ 75%]
tests/test_pipeline.py::test_cli_modes[process] PASSED                                                                                              [ 79%]
tests/test_pipeline.py::test_cli_modes[analyze] PASSED                                                                                              [ 83%]
tests/test_pipeline.py::test_cli_modes[stats] PASSED                                                                                                [ 87%]
tests/test_pipeline.py::test_cli_errors[missing.json-None-1] PASSED                                                                                 [ 91%]
tests/test_pipeline.py::test_cli_errors[broken.json-{oops-3] PASSED                                                                                 [ 95%]
tests/test_pipeline.py::test_cli_errors[data.txt-text-3] PASSED                                                                                     [100%]

=================================================================== 24 passed in 0.43s ===================================================================
```

### 4.3. Coverage

Команды: `python -m coverage run --source=src,main -m pytest tests/` и `python -m coverage report -m`

```
Name                                       Stmts   Miss  Cover
--------------------------------------------------------------
main.py                                       56      1    98%
src\contactcli\__init__.py                     6      0   100%
src\contactcli\analyzers\__init__.py           2      0   100%
src\contactcli\analyzers\analyzer.py          60      2    97%
src\contactcli\decorators\__init__.py          2      0   100%
src\contactcli\decorators\tools.py            45      0   100%
src\contactcli\factories\__init__.py           2      0   100%
src\contactcli\factories\transformers.py      23      0   100%
src\contactcli\logger.py                      19      0   100%
src\contactcli\pipeline\__init__.py            2      0   100%
src\contactcli\pipeline\processor.py          39      1    97%
--------------------------------------------------------------
TOTAL                                        256      4    98%

```

### 4.4. Что покрывают тесты

| Модуль | Число тестов | Проверки |
|---|:---:|---|
| Фабрики | 5 | Категория, имя, домен, объединение в конвейер, пустой ввод |
| Декораторы | 3 | Подсчёт вызовов и сохранение имени, повтор при ошибке, исчерпание попыток |
| ContactBook | 8 | Магические методы, JSON, CSV, дубликаты, статистика, пустая книга, нет поля, нет файла |
| Конвейер и CLI | 8 | Сортировка, экспорт в CSV, три режима, коды 1 и 3 |

Граничные случаи: пустой ввод, пустая книга, отсутствующее поле, несуществующий файл, повреждённый JSON, неподдерживаемое расширение.

## 5. Результаты профилирования

### 5.1–5.3. cProfile, timeit и сравнение режимов

Команда запуска: `python examples/profile_report.py`.

Используется один набор из 5000 сгенерированных контактов. cProfile выводит 5 функций по накопленному времени одного прогона всех режимов. timeit измеряет два фильтра по 1000 вызовов и три режима по 20 вызовов.

```
[ВСТАВИТЬ: полный вывод скрипта]
```

Топ-5 функций cProfile:

| Функция | Вызовов | Накопленное время (с) |
|---|:---:|:---:|
| run_modes (profile_report.py) | 1 | 0.028 |
| ContactPipeline.__call__ (processor.py) | 1 | 0.020 |
| measure_time.wrapper (tools.py) | 1 | 0.020 |
| ContactPipeline.process (processor.py) | 1 | 0.020 |
| ContactBook.__init__ (analyzer.py) | 1 | 0.016 |

Фильтры (timeit, 1000 вызовов):

| Функция | Всего (с) | Один вызов (мс) |
|---|:---:|:---:|
| category_filter | 0.5749 | 0.575 |
| name_search | 0.9657 | 0.966 |

Сравнение режимов (20 запусков):

| Режим | Всего (с) | Один запуск (мс) |
|---|:---:|:---:|
| process | 0.1942 | 9.712 |
| analyze | 0.0786 | 3.928 |
| stats | 0.0476 | 2.379 |

### 5.4. Узкое место и рекомендация по оптимизации

Узкое место: ContactBook.__init__ (2 вызова, 0,016 с из 0,028 с общего времени). При каждом применении фильтра создаётся новая книга и все записи заново проходят проверку _validate, хотя уже были проверены при загрузке

Выполненная оптимизация: поиск дубликатов переписан с перебора пар (O(n²)) на словарь с одним проходом по списку (O(n)). Наивная версия оставлена в `profile_report.py` только для сравнения.

| Версия | Время (мс) |
|---|:---:|
| Наивная, O(n²) | 86.998 |
| Со словарём, O(n) | 2.931 |

Отношение времени до/после: 29,7 раз.


## 6. Выводы

### 6.1. Что удалось

- Реализованы три режима CLI и загрузка двух форматов (JSON и CSV).
- Созданы три фильтра-замыкания, конвейерная фабрика и четыре декоратора.
- Реализованы поиск дубликатов, группировка по категориям и статистика по доменам почты.
- Добавлены обработка ошибок с кодами завершения и журнал в консоль и файл.
- Написано 24 теста, измерено покрытие и выполнено профилирование с одной оптимизацией.

### 6.2. Ограничения и трудности

- Интерактивное добавление и удаление контактов не реализовано, утилита анализирует входной файл.
- Формат телефона и адреса электронной почты не проверяется.
- Дубликаты определяются только по имени.
- Экспорт в CSV доступен только в режиме process.
- Пр
и разбиении проекта на пакеты возникла ошибка `ImportError`: из-за опечатки в имени класса в `__init__.py` не работал импорт `ContactBook`. Научился читать трейсбек снизу вверх, находить файл и строку с ошибкой и проверять цепочку импортов между модулями.

### 6.3. Возможные улучшения

Добавить команды добавления и удаления контактов, проверку формата email и телефона, импорт из vCard, ротацию журнала, CI через GitHub Actions и установку через pip.

## Приложение А. Примеры запуска

```
python main.py -i data/input.json -o data/output.json -m process --category работа
python main.py -i data/input.json -o data/output.json -m analyze --search "Иван"
python main.py -i data/input.json -o data/output.json -m stats --domain example.com
python main.py -i data/input.json -o data/output.csv -m process -v
```

## Приложение Б. Пример журнала

```
[2026-12-21 23:09:03] [INFO] contactcli.main: Запуск в режиме process
[2026-12-21 23:09:03] [DEBUG] contactcli.decorators.tools: Вызов from_json
[2026-12-21 23:09:03] [DEBUG] contactcli.decorators.tools: from_json завершена
[2026-12-21 23:09:03] [DEBUG] contactcli.pipeline.processor: Было 3, осталось 2
[2026-12-21 23:09:03] [DEBUG] contactcli.decorators.tools: process: 0.002523 с
[2026-12-21 23:09:03] [INFO] contactcli.main: Результат сохранён в data/output.json
```

## Приложение В. История коммитов

```
* 616101e (HEAD -> main, origin/main) docs: add README and report
*   74f286c merge: feature/tests
|\  
| * 3a28b1d (origin/feature/tests, feature/tests) perf: add profiling script
| * 98f0bfb test: add unit tests
|/  
*   30129b7 merge: feature/cli
|\  
| * ef5b05f (origin/feature/cli, feature/cli) feat: add CLI
|/  
*   65e32d5 merge: feature/core
|\  
| * cc4b610 (origin/feature/core, feature/core) feat: add pipeline and logging
| * 195b65c feat: add ContactBook class
| * 372cf72 feat: add filter factories
| * b5f7a0c feat: add decorators
|/  
* 7db1142 chore: init project structure
```

---
