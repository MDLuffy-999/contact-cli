import json
import pytest
from contactcli import ContactBook
def test_magic_methods(contacts):
    book = ContactBook(contacts)
    assert len(book) == 3
    assert "3" in str(book)
    assert len(list(book)) == 3
def test_from_json(tmp_path, contacts):
    path = tmp_path / "c.json"
    path.write_text(json.dumps(contacts), encoding="utf-8")
    assert len(ContactBook.from_json(path)) == 3
def test_from_csv(tmp_path):
    path = tmp_path / "c.csv"
    path.write_text(
        "name,phone,email,category,added_at\n"
        "Анна,1,a@mail.ru,дом,2026-01-01\n",
        encoding="utf-8",
    )
    assert len(ContactBook.from_csv(path)) == 1
def test_duplicates(contacts):
    book = ContactBook(contacts + [dict(contacts[0])])
    assert len(book.find_duplicates()) == 1
def test_stats(contacts):
    stats = ContactBook(contacts).stats()
    assert stats["categories"]["работа"] == 2
    assert stats["domains"]["example.com"] == 2
def test_empty_book():
    assert ContactBook([]).stats()["total"] == 0
def test_missing_field():
    with pytest.raises(ValueError):
        ContactBook([{"name": "Без телефона"}])
def test_missing_file():
    with pytest.raises(FileNotFoundError):
        ContactBook.from_json("no_such_file.json")