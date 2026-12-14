from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm
from django.db import transaction

from .models import Student


class RegistrationForm(UserCreationForm):
    class_num = forms.TypedChoiceField(
        label="Класс", choices=[(9, "9"), (10, "10"), (11, "11")], coerce=int,
    )

    class Meta:
        model = get_user_model()
        fields = ["username", "class_num"]
        labels = {"username": "Логин"}

    @transaction.atomic
    def save(self):
        user = super().save()
        Student.objects.create(user=user, class_num=self.cleaned_data["class_num"])
        return user
