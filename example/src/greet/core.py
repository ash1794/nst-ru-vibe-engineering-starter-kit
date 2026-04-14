import os

GREETINGS = {
    "en": "Hello",
    "es": "Hola",
    "fr": "Bonjour",
    "hi": "Namaste",
}


def greet(name: str, lang: str | None = None) -> str:
    """Return a friendly greeting for ``name`` in the requested language.

    The language defaults to the GREET_LANG environment variable, or English
    if the variable is unset or names an unsupported language.
    """
    if not name:
        raise ValueError("name must not be empty")

    resolved = (lang or os.environ.get("GREET_LANG") or "en").lower()
    prefix = GREETINGS.get(resolved, GREETINGS["en"])
    return f"{prefix}, {name}!"
