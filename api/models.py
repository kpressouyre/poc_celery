from django.apps import apps
from django.core.exceptions import ValidationError
from django.db import models


from functools import lru_cache

@staticmethod
@lru_cache
def get_allowed_models():
    return [
        f"{m.__module__}.{m.__name__}"
        for m in apps.get_models()
        if m._meta.app_label.startswith("api")
    ]

# Create your models here.
class JsdTicket(models.Model):
    title = models.CharField()
    description = models.TextField()
    user_custom_field_id = models.IntegerField()

    def __str__(self):
        return self.title


class JsdFieldType(models.Model):
    type_choices = {
        "str": "String",
        "number": "Number",
        "bool": "Boolean",
        "model": "Model"
    }
    name = models.CharField()
    type = models.CharField(choices=type_choices)
    regex = models.CharField(blank=True, null=True)
    queryset = models.CharField(blank=True, null=True)
    model_path = models.CharField(blank=True, null=True)

    def __str__(self):
        return self.name

    def clean(self):
        allowed_models = get_allowed_models()
        if self.model_path and self.model_path not in allowed_models:
            raise ValidationError(f"type must be {allowed_models}")
        


class JsdField(models.Model):
    size_choices = {
        "S": "Small",
        "M": "Medium",
        "L": "Large",
    }
    ticket = models.ForeignKey(JsdTicket, on_delete=models.CASCADE)
    type = models.ForeignKey(JsdFieldType, on_delete=models.SET_NULL, null=True)
    custom_field_id = models.IntegerField()
    row = models.IntegerField()
    column = models.IntegerField()
    size = models.CharField(max_length=1, choices=size_choices)
