
from django.db import models

class AboutProfile(models.Model):
    full_name = models.CharField(max_length=120)
    headline = models.CharField(max_length=200)
    bio = models.TextField()
    portrait = models.ImageField(upload_to="profile/", blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.full_name


class Skill(models.Model):
    LEVEL_CHOICES = [
        ("beginner", "Beginner"),
        ("intermediate", "Intermediate"),
        ("advanced", "Advanced"),
    ]
    name = models.CharField(max_length=80)
    category = models.CharField(max_length=80, blank=True)
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES, default="intermediate")
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "name"]

    def __str__(self):
        return self.name


class Photo(models.Model):
    title = models.CharField(max_length=140)
    caption = models.CharField(max_length=250, blank=True)
    image = models.ImageField(upload_to="photos/")
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title