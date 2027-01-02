from django.contrib.auth.forms import UserCreationForm
from django import forms

from .models import Cook


class CookCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = Cook
        fields = UserCreationForm.Meta.fields + (
            "first_name",
            "last_name",
            "email",
            "years_of_experience",
        )


class CookUpdateForm(forms.ModelForm):
    cook_password = forms.CharField(
        label="This cook's password",
        widget=forms.PasswordInput,
        strip=False,
    )

    class Meta:
        model = Cook
        fields = ["username", "first_name", "last_name", "email", "years_of_experience"]

    def clean_cook_password(self):
        password = self.cleaned_data["cook_password"]
        if not self.instance.check_password(password):
            raise forms.ValidationError("Incorrect password for this cook.")
        return password


class CookDeleteForm(forms.Form):
    cook_password = forms.CharField(
        label="This cook's password",
        widget=forms.PasswordInput,
        strip=False,
    )

    def __init__(self, *args, cook, **kwargs):
        super().__init__(*args, **kwargs)
        self.cook = cook

    def clean_cook_password(self):
        password = self.cleaned_data["cook_password"]
        if not self.cook.check_password(password):
            raise forms.ValidationError("Incorrect password for this cook.")
        return password


class DishSearchForm(forms.Form):
    name = forms.CharField(
        max_length=150,
        required=False,
        label="",
        widget=forms.TextInput(
            attrs={"placeholder": "Search by name"}
        ),
    )


class DishTypeSearchForm(forms.Form):
    name = forms.CharField(
        max_length=150,
        required=False,
        label="",
        widget=forms.TextInput(
            attrs={"placeholder": "Search by name"}
        ),
    )


class IngredientSearchForm(forms.Form):
    name = forms.CharField(
        max_length=150,
        required=False,
        label="",
        widget=forms.TextInput(
            attrs={"placeholder": "Search by name"}
        ),
    )


class CookSearchForm(forms.Form):
    name = forms.CharField(
        max_length=150,
        required=False,
        label="",
        widget=forms.TextInput(
            attrs={"placeholder": "Search by username"}
        ),
    )