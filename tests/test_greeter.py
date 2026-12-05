import pytest

from app.greeter import greet


@pytest.mark.parametrize(
    ("name", "expected"),
    [
        pytest.param("world", "Hello, world!", id="world"),
        pytest.param("Ada", "Hello, Ada!", id="named"),
    ],
)
def test_greet_returns_greeting(name: str, expected: str) -> None:
    assert greet(name) == expected
