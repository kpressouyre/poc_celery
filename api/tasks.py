import requests

from celery import shared_task


@shared_task
def call_sleep(duration: float = 1):
    response = requests.get(
        "http://app:8000/api/sleep/",
        params={"duration": duration},
        timeout=30,
    )

    response.raise_for_status()

    return response.json()
