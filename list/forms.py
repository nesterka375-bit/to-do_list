from django import forms

from list.models import Task, Tag


class TaskForm(forms.ModelForm):

    class Meta:
        model = Task
        fields = (
            "content",
            "deadline",
            "is_complete",
            "tags"
        )
        widgets = {
            "content": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter content"
                }
            ),
            "deadline": forms.DateTimeInput(
                attrs={
                    "type": "datetime-local",
                    "class": "form-control",
                }
            ),
            "is_complete": forms.CheckboxInput(
                attrs={
                    "class": "form-check-input"
                }
            ),
            "tags": forms.SelectMultiple(
                attrs={
                    "class": "form-select",
                    "size": 8}
            ),
        }


class TagForm(forms.ModelForm):

    class Meta:
        model = Tag
        fields = ("name",)
        widgets = {
            "content": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter tag's name"
                }
            ),
        }
