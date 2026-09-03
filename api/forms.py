from django import forms
from django.apps import apps

from .models import JsdFieldType


class JsdFieldTypeForm(forms.ModelForm):
    application = forms.ChoiceField(
        label="Application",
        choices=[],
        required=False,
    )
    model = forms.ChoiceField(
        label="Model",
        choices=[],
        required=False,
    )

    class Meta:
        model = JsdFieldType
        fields = "__all__"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Applications
        applications = sorted({
            m._meta.app_label
            for m in apps.get_models()
            if m._meta.app_label.startswith("api")
        })

        self.fields["application"].choices = [
            ("", "---------"),
            *[
                (app, app)
                for app in applications
            ],
        ]

        # Application sélectionnée
        application = self.data.get("application")

        # Si on est en modification et pas en POST
        if not application and self.instance.model_path:
            for m in apps.get_models():
                path = f"{m.__module__}.{m.__name__}"

                if path == self.instance.model_path:
                    application = m._meta.app_label
                    break

        # Models de l'application
        if application:
            self.fields["model"].choices = [
                (
                    f"{m.__module__}.{m.__name__}",
                    m.__name__,
                )
                for m in apps.get_models()
                if m._meta.app_label == application
            ]

    def save(self, commit=True):
        instance = super().save(commit=False)

        instance.model_path = self.cleaned_data.get("model")

        if commit:
            instance.save()
            self.save_m2m()

        return instance
