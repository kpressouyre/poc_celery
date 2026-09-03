import requests
import time

from celery import shared_task


@shared_task
def call_sleep(duration: float = 1):
    response = requests.get(
        "http://app:8000/api/sleep/",
        params={"duration": duration},
        timeout=30,
    )
    time.sleep(20)

    response.raise_for_status()

    return response.json()


@shared_task
def test_gevent(name):
    print(f"[{name}] 1 - START")

    time.sleep(5)

    print(f"[{name}] 2 - AFTER SLEEP")

    response = requests.get(
        "http://app:8000/api/sleep/",
        params={"duration": 10},
        timeout=30,
    )

    print(f"[{name}] 3 - AFTER HTTP")

    time.sleep(5)

    print(f"[{name}] 4 - END")

    return response.json()
