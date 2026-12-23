from django.shortcuts import render
from .models import (
    AboutProfile,
    Certification,
    Education,
    LearningTopic,
    Photo,
    Project,
    Skill,
)


def home(request):
    profile = AboutProfile.objects.order_by("-updated_at").first()
    educations = Education.objects.all()
    skills = Skill.objects.all()
    projects = Project.objects.all()
    learning_topics = LearningTopic.objects.all()
    certifications = Certification.objects.all()
    photos = Photo.objects.filter(is_published=True)
    return render(
        request,
        "frontend.html",
        {
            "profile": profile,
            "educations": educations,
            "skills": skills,
            "projects": projects,
            "learning_topics": learning_topics,
            "certifications": certifications,
            "photos": photos,
        },
    )
