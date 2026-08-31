import time

from api.tasks import call_sleep

start = time.perf_counter()

tasks = [
    call_sleep.delay(15)
    for _ in range(100)
]

results = [
    task.get(timeout=30)
    for task in tasks
]

print(f"Total: {time.perf_counter() - start:.2f}s")
