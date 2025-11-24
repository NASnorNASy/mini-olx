from .models import Category, Ad
from django.forms import ModelForm, Textarea, TextInput, Select, ClearableFileInput


class CategoryForm(ModelForm):
    class Meta:
        model = Category
        fields = ["name"]

        widgets = {
            "name": TextInput(
                attrs={"class": "form-control", "placeholder": "Name of the category"}
            ),
        }


class AdForm(ModelForm):
    class Meta:
        model = Ad
        fields = ["title", "description", "image", "price", "category"]

        widgets = {
            "title": TextInput(
                attrs={"class": "form-control", "placeholder": "Title of the ad"}
            ),
            "description": Textarea(
                attrs={
                    "class": "form-control",
                    "placeholder": "Description of the ad",
                    "rows": 5,
                }
            ),
            "image": ClearableFileInput(attrs={"class": "form-control"}),
            "price": TextInput(
                attrs={"class": "form-control", "placeholder": "Price of the ad"}
            ),
            "category": Select(attrs={"class": "form-control"}),
        }
