from django import forms

from .models import ProgramReview


class ProgramReviewForm(forms.ModelForm):
    class Meta:
        model = ProgramReview
        fields = ["author_nickname", "content", "rating"]
        widgets = {
            "author_nickname": forms.TextInput(attrs={"placeholder": "Ник"}),
            "content": forms.Textarea(attrs={"rows": 5, "placeholder": "Текст отзыва"}),
            "rating": forms.NumberInput(attrs={"min": 1, "max": 10}),
        }
