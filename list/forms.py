from django import forms

from list.models import Task


class TaskForm(forms.ModelForm):

    class Meta:
        model = Task
        fields = (
            "content",
            "datetime",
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
                    "class": "form-control",
                    "placeholder": "Enter date & time deadline",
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
