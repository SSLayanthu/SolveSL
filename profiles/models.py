from django.db import models
from django.contrib.auth import get_user_model


class Profile(models.Model):
    user = models.OneToOneField(get_user_model(), on_delete=models.CASCADE, related_name='profile')
    name = models.CharField(max_length=200, blank=True)
    location = models.CharField(max_length=200, blank=True)
    expertise = models.CharField(max_length=500, blank=True)
    portfolio_url = models.URLField(blank=True)
    achievements = models.TextField(blank=True)

    def __str__(self) -> str:
        return self.name or str(self.user)

# Create your models here.
