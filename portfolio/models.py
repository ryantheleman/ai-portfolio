from django.db import models
from django.urls import reverse


class Project(models.Model):
    title = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    order = models.PositiveSmallIntegerField()
    category = models.CharField(max_length=60)
    summary = models.CharField(max_length=240)
    problem = models.TextField()
    tools = models.JSONField(default=list)
    features = models.JSONField(default=list)
    contribution = models.TextField()
    challenge = models.TextField()
    lesson = models.TextField()
    image = models.CharField(max_length=120, blank=True)
    visual_caption = models.CharField(max_length=200)
    demo_url = models.URLField(blank=True)
    repository_url = models.URLField(blank=True)
    video = models.CharField(max_length=120, blank=True)

    class Meta:
        ordering = ("order", "pk")

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("project", kwargs={"slug": self.slug})
