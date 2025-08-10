from django import forms
from .models import Challenge


class ChallengeForm(forms.ModelForm):
    class Meta:
        model = Challenge
        fields = [
            'title',
            'description',
            'category',
            'tags',
            'is_anonymous',
        ]
        widgets = {
            'description': forms.Textarea(attrs={'rows': 6}),
            'tags': forms.TextInput(attrs={'placeholder': 'e.g., health, transport'}),
        }

