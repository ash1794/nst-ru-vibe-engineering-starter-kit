import pytest

from greet import greet
from greet.cli import main


def test_default_language_is_english():
    assert greet("Ada") == "Hello, Ada!"


@pytest.mark.parametrize(
    "lang,expected",
    [
        ("en", "Hello, Ada!"),
        ("es", "Hola, Ada!"),
        ("fr", "Bonjour, Ada!"),
        ("hi", "Namaste, Ada!"),
    ],
)
def test_supported_languages(lang, expected):
    assert greet("Ada", lang=lang) == expected


def test_unknown_language_falls_back_to_english():
    assert greet("Ada", lang="zz") == "Hello, Ada!"


def test_empty_name_raises():
    with pytest.raises(ValueError):
        greet("")


def test_env_var_picks_language(monkeypatch):
    monkeypatch.setenv("GREET_LANG", "es")
    assert greet("Ada") == "Hola, Ada!"


def test_cli_prints_greeting(capsys):
    rc = main(["Ada", "--lang", "fr"])
    captured = capsys.readouterr()
    assert rc == 0
    assert captured.out.strip() == "Bonjour, Ada!"


def test_cli_rejects_empty_name(capsys):
    rc = main([""])
    captured = capsys.readouterr()
    assert rc == 2
    assert "error" in captured.err
