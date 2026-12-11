from django.shortcuts import get_object_or_404, render

from .models import Project


def home(request):
    return render(request, "portfolio/home.html", {"projects": Project.objects.all()})


def projects(request):
    return render(request, "portfolio/projects.html", {"projects": Project.objects.all()})


def project(request, slug):
    current = get_object_or_404(Project, slug=slug)
    following = Project.objects.filter(order__gt=current.order).first()
    return render(request, "portfolio/project.html", {"project": current, "following": following})


def profile(request, section):
    return render(request, f"portfolio/{section}.html")
