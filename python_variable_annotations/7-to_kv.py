#!/usr/bin/env python3
"""Provide a function that returns a string and a squared number."""
from typing import Tuple, Union


def to_kv(k: str, v: Union[int, float]) -> Tuple[str, float]:
    """Return a tuple containing the string and the square of v."""
    return (k, v ** 2)
