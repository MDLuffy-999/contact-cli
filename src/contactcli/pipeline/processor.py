import csv
import json
import logging
from pathlib import Path
from ..analyzers import FIELDS, ContactBook
from ..decorators import measure_time
from ..factories import create_pipeline
logger = logging.getLogger(__name__)
def export(data, path):
    """Сохранить данные в JSON или CSV (CSV только для списка)."""
    path = Path(path)
    is_csv = path.suffix.lower() == ".csv"
    if is_csv and not isinstance(data, list):
        raise ValueError("CSV поддерживается только в режиме process")
    path.parent.mkdir(parents=True, exist_ok=True)
    if is_csv:
        with path.open("w", encoding="utf-8-sig", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(data)
    else:
        text = json.dumps(data, ensure_ascii=False, indent=2)
        path.write_text(text, encoding="utf-8")
class ContactPipeline:
    """Конвейер обработки книги контактов."""
    def __init__(self, filters=()):
        self._filters = list(filters)
        self._result = []
    def __len__(self):
        return len(self._filters)
    def __iter__(self):
        return iter(self._result)
    def __str__(self):
        return f"ContactPipeline: фильтров {len(self)}"
    def __call__(self, book):
        return self.process(book)
    @measure_time
    def process(self, book):
        """Отфильтровать и отсортировать по имени."""
        filtered = book(create_pipeline(self._filters))
        self._result = sorted(filtered, key=lambda c: c["name"].casefold())
        logger.debug("Было %d, осталось %d", len(book), len(self._result))
        return ContactBook(self._result)