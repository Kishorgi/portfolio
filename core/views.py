from django.shortcuts import render
from .models import Profile, Project, Skill, Certification, Achievement, Education


def home(request):
    profile = Profile.objects.first() or Profile(
        name="Your Name", title="Add your profile at /admin"
    )
    return render(request, "core/index.html", {
        "p": profile,
        "projects": Project.objects.all(),
        "skills": Skill.objects.all(),
        "certs": Certification.objects.all(),
        "achievements": Achievement.objects.all(),
        "education": Education.objects.all(),
    })