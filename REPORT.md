Отчёт
Название проекта: contact-cli
Предметная область: Система управления контактами
Мазунин Роман ИТ-4
Репозиторий: https://github.com/MDLuffy-999/contact-cli
---
Консольное приложение для хранения, поиска, фильтрации и экспорта контактов.
Пользователь хранит контакты в JSON- или CSV-файле и может искать их по
категории, части имени и домену электронной почты, находить дубликаты,
группировать контакты по категориям и считать статистику по доменам почты.
Утилита предназначена для тех, кому нужно быстро разобрать список контактов
без графического интерфейса.
| Поле | Тип | Описание |
|---|---|---|
| `name` | str | имя и фамилия контакта |
| `phone` | str | номер телефона |
| `email` | str | адрес электронной почты |
| `category` | str | категория (работа, учёба и т.д.) |
| `added_at` | str | дата добавления (ГГГГ-ММ-ДД) |

Формат входного файла: `.json` (также поддерживается `.csv`).

Обоснование выбора формата: контакт - запись из нескольких именованных полей,
поэтому выбран JSON: он удобно читается человеком и напрямую превращается в
список словарей. CSV добавлен как второй формат для выгрузок из таблиц.

Пример входных данных:

```json
[
  {"name": "Иван Петров", "phone": "+7-921-123-45-67", "email": "ivan@example.com", "category": "работа", "added_at": "2026-01-15"},
  {"name": "Мария Сидорова", "phone": "+7-911-987-65-43", "email": "maria@gmail.com", "category": "учёба", "added_at": "2026-02-20"},
  {"name": "Алексей Козлов", "phone": "+7-903-555-12-34", "email": "alex@example.com", "category": "работа", "added_at": "2026-03-05"}
]
```

---
Структура каталога:
```
contact-cli/
├── README.md
├── REPORT.md
├── LICENSE
├── requirements.txt
├── .gitignore
├── main.py
├── data/
│   ├── input.json
│   ├── output.json   (в .gitignore)
│   └── app.log       (в .gitignore)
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

Описание модулей:
| Модуль | Назначение |
|---|---|:---:|
| `factories/` | Фабрики-замыкания для фильтрации контактов |
| `decorators/` | Декораторы `log_calls`, `count_calls`, `retry`, `measure_time` | 
| `analyzers/` | Класс `ContactBook` с магическими методами и класс-методами |
| `pipeline/` | Класс `ContactPipeline` и функция экспорта |
| `logger.py` | Настройка логирования в консоль и файл |
| `main.py` | CLI-интерфейс |
| `tests/` | Юнит-тесты |
---
Результаты тестирования:
[python -m pytest tests/ -v]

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

[coverage report]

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

Что покрывают тесты:
 Модуль | Количество тестов | Что проверяется |
|---|:---:|---|
| Фабрики | 4 | фильтры по категории, имени, домену, объединение в конвейер |
| Декораторы | 3 | подсчёт вызовов, повтор при ошибке, исчерпание попыток |
| Класс-анализатор | 5 | магические методы, `from_json`, `from_csv`, дубликаты, статистика |
| Конвейер и CLI | 5 | сортировка, экспорт в CSV, три режима CLI |
| Граничные случаи | 7 | пустой ввод, пустая книга, нет поля, несуществующий файл, коды выхода 1 и 3 |
---
Результаты профилирования:
python examples/profile_report.py
85132 function calls (85108 primitive calls) in 0.029 seconds

   Ordered by: cumulative time
   List reduced from 52 to 5 due to restriction <5>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    0.000    0.000    0.028    0.028 C:\Users\Пользователь\Documents\contact-cli\examples\profile_report.py:22(run_modes)
        1    0.000    0.000    0.020    0.020 C:\Users\Пользователь\Documents\contact-cli\src\contactcli\pipeline\processor.py:35(__call__)
        1    0.000    0.000    0.020    0.020 C:\Users\Пользователь\Documents\contact-cli\src\contactcli\decorators\tools.py:42(wrapper)
        1    0.000    0.000    0.020    0.020 C:\Users\Пользователь\Documents\contact-cli\src\contactcli\pipeline\processor.py:37(process)
        2    0.000    0.000    0.016    0.008 C:\Users\Пользователь\Documents\contact-cli\src\contactcli\analyzers\analyzer.py:29(__init__)


category_filter       1000 вызовов: 0.5749 с, один: 0.575 мс
name_search           1000 вызовов: 0.9657 с, один: 0.966 мс
mode process            20 вызовов: 0.1942 с, один: 9.712 мс
mode analyze            20 вызовов: 0.0786 с, один: 3.928 мс
mode stats              20 вызовов: 0.0476 с, один: 2.379 мс
duplicates O(n^2)        1 вызовов: 0.0870 с, один: 86.998 мс
duplicates O(n)          1 вызовов: 0.0029 с, один: 2.931 мс

Рекомендации по оптимизации:
Поиск дубликатов переписан с O(n²) на словарь O(n). На 5000 записей вышло  86.998 мс против 2.931 мс
Также в конвейере данные повторно проверяются при создании нового ContactBook. Для уже проверенных записей эту проверку можно пропускать.
---
Выводы:
- Реализованы 3 фабрики-замыкания и `create_pipeline`, 4 декоратора,
  2 класс-метода, магические методы и класс-конвейер.
- Сделан CLI с 3 режимами, тремя специфичными аргументами и кодами выхода.
- Логирование в консоль и в файл с уровнями DEBUG, INFO, WARNING, ERROR.