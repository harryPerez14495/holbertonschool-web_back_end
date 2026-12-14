#!/usr/bin/env python3
"""Provide a function to calculate the sum of a list of floats."""
from typing import List


def sum_list(input_list: List[float]) -> float:
    """Return the sum of all floating-point numbers in a list."""
    return sum(input_list, 0.0)
