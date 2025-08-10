from django.db import models
from django.contrib.auth import get_user_model
from challenges.models import Challenge


class Solution(models.Model):
    class SolutionStatus(models.TextChoices):
        DRAFT = 'draft', 'Draft'
        PUBLISHED = 'published', 'Published'

    challenge = models.ForeignKey(Challenge, on_delete=models.CASCADE, related_name='solutions')
    author = models.ForeignKey(get_user_model(), on_delete=models.CASCADE, related_name='solutions')
    body = models.TextField()
    votes = models.IntegerField(default=0)
    status = models.CharField(max_length=20, choices=SolutionStatus.choices, default=SolutionStatus.PUBLISHED)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return f"Solution to {self.challenge.title} by {self.author}"

# Create your models here.
