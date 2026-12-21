import csv
import json
from collections import Counter
from pathlib import Path
from ..decorators import count_calls, log_calls, retry
FIELDS = ("name", "phone", "email", "category", "added_at")
@retry(times=3)
def _read_text(path):
    """Прочитать файл (utf-8, в том числе с BOM)."""
    return Path(path).read_text(encoding="utf-8-sig")
def _validate(records):
    """Проверить структуру данных и вернуть копии записей."""
    if not isinstance(records, list):
        raise ValueError("Ожидается список контактов")
    result = []
    for number, record in enumerate(records, start=1):
        if not isinstance(record, dict):
            raise ValueError(f"Запись {number}: ожидается объект")
        bad = [f for f in FIELDS if not isinstance(record.get(f), str)]
        if bad:
            raise ValueError(
                f"Запись {number}: нет полей или это не строки: "
                f"{', '.join(bad)}"
            )
        result.append({f: record[f].strip() for f in FIELDS})
    return result
class ContactBook:
    """Книга контактов."""
    def __init__(self, contacts=()):
        self._contacts = _validate(list(contacts))
    @classmethod
    @log_calls
    def from_json(cls, path):
        """Создать книгу из JSON-файла."""
        return cls(json.loads(_read_text(path)))
    @classmethod
    @log_calls
    def from_csv(cls, path):
        """Создать книгу из CSV-файла с заголовком."""
        lines = _read_text(path).splitlines()
        return cls(csv.DictReader(lines))
    @property
    def contacts(self):
        """Копия списка контактов (инкапсуляция)."""
        return [dict(c) for c in self._contacts]
    def __len__(self):
        return len(self._contacts)
    def __iter__(self):
        return iter(self.contacts)  
    def __str__(self):
        return f"ContactBook: {len(self)} контактов"
    def __call__(self, contact_filter):
        """Применить фильтр и вернуть новую книгу."""
        return type(self)(contact_filter(self.contacts))
    @count_calls
    def find_duplicates(self):
        """Группы контактов с одинаковыми именами (за O(n))."""
        groups = {}
        for contact in self:
            key = " ".join(contact["name"].casefold().split())
            groups.setdefault(key, []).append(contact)
        return [group for group in groups.values() if len(group) > 1]
    def group_by_category(self):
        """Словарь: категория -> список имён."""
        groups = {}
        for contact in self:
            groups.setdefault(contact["category"], []).append(contact["name"])
        return groups
    def count_domains(self):
        """Количество контактов по доменам почты."""
        return dict(Counter(
            c["email"].rpartition("@")[2].casefold()
            for c in self if "@" in c["email"]
        ))
    def stats(self):
        """Сводная статистика."""
        return {
            "total": len(self),
            "categories": dict(Counter(c["category"] for c in self)),
            "domains": self.count_domains(),
        }