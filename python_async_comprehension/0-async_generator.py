#!/usr/bin/env python3
"""Implement an asynchronous generator that yields random floating-point
numbers between zero and ten at one-second intervals.
"""

import asyncio
import random
from typing import AsyncGenerator


async def async_generator() -> AsyncGenerator[float, None]:
    """Generate ten random floating-point numbers asynchronously.

    Wait one second before yielding each random number between
    zero and ten without blocking the event loop.
    """
    for _ in range(10):
        await asyncio.sleep(1)
        yield random.uniform(0, 10)
