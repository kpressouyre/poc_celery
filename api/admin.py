from django.apps import apps
from django.contrib import admin
from django.http import JsonResponse
from django.urls import path

# Register your models here.
from .forms import JsdFieldTypeForm
from .models import JsdField, JsdFieldType, JsdTicket

class JsdFieldInline(admin.TabularInline):
    model = JsdField
    extra = 1

@admin.register(JsdTicket)
class JsdTicketAdmin(admin.ModelAdmin):
    inlines = [
        JsdFieldInline,
    ]
    fields = ["title", "description", "user_custom_field_id"]

@admin.register(JsdFieldType)
class JsdFieldTypeAdmin(admin.ModelAdmin):
    form = JsdFieldTypeForm
    class Media:
        js = ("api/js/jsdfieldtype.js",)

    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path(
                "models-by-app/",
                self.admin_site.admin_view(
                    self.models_by_app
                ),
                name="jsdfieldtype_models_by_app",
            ),
        ]

        return custom_urls + urls

    def models_by_app(self, request):
        app_label = request.GET.get("application")
        models = [
            {
                "value": f"{model.__module__}.{model.__name__}",
                "label": model.__name__,
            }
            for model in apps.get_models()
            if (
                model._meta.app_label == app_label
                and app_label.startswith("api")
            )
        ]
        models.sort(key=lambda x: x["label"])

        return JsonResponse(models, safe=False)


@admin.register(JsdField)
class JsdFieldAdmin(admin.ModelAdmin):
    fields = ["type", "custom_field_id", "row", "column", "size"]
