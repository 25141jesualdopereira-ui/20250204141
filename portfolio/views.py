from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import ContactForm
from .models import Education, Experience, Profile, Project, Skill


def home(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Ita nia mensajen haruka ho susesu.")
            return redirect("home")
    else:
        form = ContactForm()

    profile = Profile.objects.order_by("id").first()
    projects = Project.objects.order_by("-created_at")
    educations = Education.objects.all()
    skills = Skill.objects.all()
    experiences = Experience.objects.all()

    return render(
        request,
        "portfolio/home.html",
        {
            "profile": profile,
            "projects": projects,
            "educations": educations,
            "skills": skills,
            "experiences": experiences,
            "form": form,
        },
    )