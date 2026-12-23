from django.db import models


class AboutProfile(models.Model):
    full_name = models.CharField(max_length=120)
    headline = models.CharField(max_length=200)
    bio = models.TextField()
    portrait = models.ImageField(upload_to="profile/", blank=True)
    email = models.EmailField(default="pannagabhat886@gmail.com")
    github_url = models.URLField(default="https://github.com/PannagaBhat71")
    github_handle = models.CharField(max_length=80, default="@PannagaBhat71")
    linkedin_url = models.URLField(default="https://www.linkedin.com/in/pannaga-bhat-757840329/")
    public_repos = models.PositiveIntegerField(default=20)
    total_commits = models.PositiveIntegerField(default=240)
    stars_earned = models.PositiveIntegerField(default=17)
    featured_repo_name = models.CharField(max_length=120, default="currency--detection")
    featured_repo_stack = models.CharField(max_length=120, default="Python · YOLOv8")
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.full_name


class Education(models.Model):
    level_label = models.CharField(max_length=100)
    institution = models.CharField(max_length=160)
    percentage = models.PositiveIntegerField(default=100)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "id"]
        verbose_name_plural = "Education"

    def __str__(self):
        return f"{self.institution} ({self.percentage}%)"


class Skill(models.Model):
    LEVEL_CHOICES = [
        ("beginner", "Beginner"),
        ("intermediate", "Intermediate"),
        ("advanced", "Advanced"),
    ]
    name = models.CharField(max_length=80)
    category = models.CharField(max_length=80, blank=True)
    subtitle = models.CharField(max_length=120, blank=True)
    description = models.TextField(blank=True)
    code_snippet = models.CharField(max_length=120, blank=True)
    icon_name = models.CharField(max_length=60, default="code")
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES, default="intermediate")
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "name"]

    def __str__(self):
        return self.name


class Project(models.Model):
    badge = models.CharField(max_length=80, default="Starred · Project")
    title = models.CharField(max_length=140)
    description = models.TextField()
    display_url = models.CharField(max_length=200)
    live_url = models.URLField()
    link_label = models.CharField(max_length=60, default="View Repository")
    screenshot = models.ImageField(upload_to="projects/", blank=True)
    static_screenshot = models.CharField(max_length=200, blank=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "id"]

    def __str__(self):
        return self.title


class LearningTopic(models.Model):
    title = models.CharField(max_length=120)
    description = models.TextField()
    icon_name = models.CharField(max_length=60, default="code")
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "id"]

    def __str__(self):
        return self.title


class Certification(models.Model):
    title = models.CharField(max_length=160)
    year = models.CharField(max_length=20)
    description = models.TextField()
    tags = models.CharField(max_length=120)
    icon_name = models.CharField(max_length=60, default="verified")
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "id"]

    def __str__(self):
        return f"{self.title} ({self.year})"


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
