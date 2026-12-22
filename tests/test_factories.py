"""Тесты фабрик и декораторов."""
import pytest
from contactcli.decorators import count_calls, retry
from contactcli.factories import (create_category_filter,
                                  create_email_domain_filter,
                                  create_name_search, create_pipeline)
def test_category_filter(contacts):
    assert len(create_category_filter("РАБОТА")(contacts)) == 2
def test_name_search(contacts):
    result = create_name_search("иван")(contacts)
    assert result[0]["name"] == "Иван Петров"
def test_domain_filter(contacts):
    assert len(create_email_domain_filter("@Example.com")(contacts)) == 2
def test_pipeline_combines_filters(contacts):
    pipeline = create_pipeline([
        create_category_filter("работа"),
        create_name_search("алекс"),
    ])
    assert len(pipeline(contacts)) == 1
def test_empty_input():
    assert create_category_filter("работа")([]) == []
def test_count_calls():
    @count_calls
    def one():
        return 1
    one()
    one()
    assert one.calls == 2
    assert one.__name__ == "one"
def test_retry_succeeds_after_error():
    attempts = []
    @retry(times=3)
    def flaky():
        attempts.append(1)
        if len(attempts) < 2:
            raise OSError("временно")
        return "ok"
    assert flaky() == "ok"
def test_retry_gives_up():
    @retry(times=2)
    def broken():
        raise OSError("всегда")
    with pytest.raises(OSError):
        broken()