import pytest
from hello import greet


def test_greet_normal():
    assert greet("World") == "Hello, World!"


def test_greet_strip():
    assert greet("  Alice  ") == "Hello, Alice!"


def test_greet_empty():
    with pytest.raises(ValueError):
        greet("   ")
