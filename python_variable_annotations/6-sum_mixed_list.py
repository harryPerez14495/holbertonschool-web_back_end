#!/usr/bin/env python3
"""Provide a function to sum a mixed list of integers and floats."""
from typing import List, Union


def sum_mixed_list(mxd_lst: List[Union[int, float]]) -> float:
    """Return the sum of integers and floats as a float."""
    return sum(mxd_lst, 0.0)
