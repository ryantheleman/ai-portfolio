from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("projects/", views.projects, name="projects"),
    path("projects/<slug:slug>/", views.project, name="project"),
    path("about/", views.profile, {"section": "about"}, name="about"),
    path("skills/", views.profile, {"section": "skills"}, name="skills"),
    path("resume/", views.profile, {"section": "resume"}, name="resume"),
    path("contact/", views.profile, {"section": "contact"}, name="contact"),
]
