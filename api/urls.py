from django.urls import path

from .views import SleepView


urlpatterns = [
    path("sleep/", SleepView.as_view()),
]