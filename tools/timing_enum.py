#!/usr/bin/env python3
"""Measure login response times to detect timing-based username enumeration.
Use only on authorized targets.
"""
import statistics
import sys
import time

import requests

URL = sys.argv[1] if len(sys.argv) > 1 else "https://example.com/login"
USERNAMES = sys.argv[2].split(",") if len(sys.argv) > 2 else ["wiener", "not_a_real_user"]
PASSWORD = "A" * 100
SAMPLES = 10


def measure(username: str) -> list[float]:
    times = []
    for _ in range(SAMPLES):
        start = time.perf_counter()
        requests.post(URL, data={"username": username, "password": PASSWORD}, timeout=30)
        times.append((time.perf_counter() - start) * 1000)
    return times


for user in USERNAMES:
    samples = measure(user)
    print(f"{user:30} median={statistics.median(samples):7.1f} ms  stdev={statistics.stdev(samples):6.1f} ms")
