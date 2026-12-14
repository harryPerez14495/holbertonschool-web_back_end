#!/usr/bin/env python3
"""Execute multiple asynchronous tasks concurrently."""
import asyncio
from bisect import insort
from typing import List

task_wait_random = __import__('3-tasks').task_wait_random


async def task_wait_n(n: int, max_delay: int) -> List[float]:
    """Run n asynchronous tasks and return delays in ascending order."""
    tasks = [task_wait_random(max_delay) for _ in range(n)]
    delays: List[float] = []

    for task in asyncio.as_completed(tasks):
        insort(delays, await task)

    return delays
