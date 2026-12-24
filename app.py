"""Tiny calculator module used for plugin testing."""

import re


def add(a, b):
    return a + b


def parse_number(value):
    """Extract a numeric value from text; returns 0 when missing."""
    match = re.search(r"-?\d+(?:\.\d+)?", str(value))
    if not match:
        return 0
    return float(match.group(0))


def divide(a, b):
    return a / b
