import json
import pytest
import main
from contactcli import ContactBook, ContactPipeline, export, setup_logging
@pytest.fixture(autouse=True)
def temp_log(tmp_path, monkeypatch):
    """Не писать тестовые сообщения в настоящий data/app.log."""
    monkeypatch.setattr(
        main, "setup_logging",
        lambda verbose: setup_logging(verbose, tmp_path / "test.log"))
def test_pipeline_sorts(contacts):
    pipeline = ContactPipeline()
    result = pipeline(ContactBook(contacts))
    assert result.contacts[0]["name"] == "Алексей Козлов"
    assert len(list(pipeline)) == 3
    assert "0" in str(pipeline)
def test_export_csv(tmp_path, contacts):
    path = tmp_path / "out.csv"
    export(contacts, path)
    assert len(ContactBook.from_csv(path)) == 3
@pytest.mark.parametrize("mode", ["process", "analyze", "stats"])
def test_cli_modes(tmp_path, contacts, mode):
    source = tmp_path / "in.json"
    source.write_text(json.dumps(contacts), encoding="utf-8")
    target = tmp_path / "out.json"
    code = main.main(["-i", str(source), "-o", str(target), "-m", mode,
                      "--category", "работа"])
    assert code == 0
    assert target.exists()
@pytest.mark.parametrize("name, text, code", [
    ("missing.json", None, 1),
    ("broken.json", "{oops", 3),
    ("data.txt", "text", 3),
])
def test_cli_errors(tmp_path, name, text, code):
    source = tmp_path / name
    if text is not None:
        source.write_text(text, encoding="utf-8")
    args = ["-i", str(source), "-o", str(tmp_path / "o.json"), "-m", "stats"]
    assert main.main(args) == code