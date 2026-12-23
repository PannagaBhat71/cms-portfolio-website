from django.contrib import admin
from .models import (
    AboutProfile,
    Certification,
    Education,
    LearningTopic,
    Photo,
    Project,
    Skill,
)


@admin.register(AboutProfile)
class AboutProfileAdmin(admin.ModelAdmin):
    list_display = ("full_name", "email", "headline", "public_repos", "total_commits", "stars_earned", "updated_at")


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ("institution", "level_label", "percentage", "sort_order")
    list_editable = ("percentage", "sort_order")


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "level", "sort_order")
    list_editable = ("level", "sort_order")


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "badge", "live_url", "sort_order")
    list_editable = ("sort_order",)


@admin.register(LearningTopic)
class LearningTopicAdmin(admin.ModelAdmin):
    list_display = ("title", "icon_name", "sort_order")
    list_editable = ("sort_order",)


@admin.register(Certification)
class CertificationAdmin(admin.ModelAdmin):
    list_display = ("title", "year", "tags", "sort_order")
    list_editable = ("sort_order",)


@admin.register(Photo)
class PhotoAdmin(admin.ModelAdmin):
    list_display = ("title", "is_published", "created_at")
    list_filter = ("is_published",)
