from django import forms
from .models import Solution


class SolutionForm(forms.ModelForm):
    class Meta:
        model = Solution
        fields = [
            'body',
        ]
        widgets = {
            'body': forms.Textarea(attrs={'rows': 6}),
        }

