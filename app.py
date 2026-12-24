"""Tiny calculator module used for plugin testing."""

import math
import re

_NUMBER_RE = re.compile(
    r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?"
)


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def parse_number(value):
    """Parse a complete numeric string, allowing surrounding whitespace.

    Raises ValueError for non-numeric input and NaN/infinite values.
    """
    if not isinstance(value, str):
        raise ValueError("value must be a string")
    text = value.strip()
    if not _NUMBER_RE.fullmatch(text):
        raise ValueError(f"invalid number: {value!r}")
    number = float(text)
    if not math.isfinite(number):
        raise ValueError(f"invalid number: {value!r}")
    return number


def divide(a, b):
    if b == 0:
        raise ValueError("division by zero")
    return a / b
