import sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "src")]
@pytest.fixture
def contacts():
    """Тестовые контакты."""
    rows = [
        ("Иван Петров", "1", "ivan@example.com", "работа", "2026-01-15"),
        ("Мария Сидорова", "2", "maria@gmail.com", "учёба", "2026-02-20"),
        ("Алексей Козлов", "3", "alex@example.com", "работа", "2026-03-05"),
    ]
    keys = ("name", "phone", "email", "category", "added_at")
    return [dict(zip(keys, row)) for row in rows]