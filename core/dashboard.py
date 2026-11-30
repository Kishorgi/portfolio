from django.contrib import messages
from django.contrib.auth.decorators import user_passes_test
from django.forms import modelform_factory
from django.http import Http404
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from .models import Profile, Project, Skill, Certification, Achievement, Education

SECTIONS = {
    "projects": (Project, "Projects", "Project"),
    "skills": (Skill, "Skills", "Skill"),
    "certifications": (Certification, "Certifications", "Certification"),
    "achievements": (Achievement, "Achievements", "Achievement"),
    "education": (Education, "Education", "Education"),
}

owner_only = user_passes_test(
    lambda u: u.is_active and u.is_superuser, login_url="/login/"
)


def _section(key):
    if key not in SECTIONS:
        raise Http404
    return SECTIONS[key]


@owner_only
def home(request):
    cards = [(key, plural, model.objects.count())
             for key, (model, plural, _) in SECTIONS.items()]
    return render(request, "core/dash_home.html", {"cards": cards})


@owner_only
def profile(request):
    Form = modelform_factory(Profile, fields="__all__")
    form = Form(request.POST or None, request.FILES or None,
                instance=Profile.objects.first())
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Profile saved.")
        return redirect("dash_home")
    return render(request, "core/dash_form.html",
                  {"form": form, "title": "Edit profile"})


@owner_only
def item_list(request, key):
    model, plural, _ = _section(key)
    return render(request, "core/dash_list.html",
                  {"key": key, "title": plural, "items": model.objects.all()})


@owner_only
def item_edit(request, key, pk=None):
    model, _, singular = _section(key)
    obj = get_object_or_404(model, pk=pk) if pk else None
    Form = modelform_factory(model, fields="__all__")
    form = Form(request.POST or None, request.FILES or None, instance=obj)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Saved.")
        return redirect("dash_list", key=key)
    return render(request, "core/dash_form.html",
                  {"form": form, "title": ("Edit " if obj else "Add ") + singular,
                   "back": key})


@owner_only
@require_POST
def item_delete(request, key, pk):
    model, _, _ = _section(key)
    get_object_or_404(model, pk=pk).delete()
    messages.success(request, "Deleted.")
    return redirect("dash_list", key=key)