import json
from pathlib import Path

from django.db import migrations


def load_projects(apps, schema_editor):
    Project = apps.get_model("portfolio", "Project")
    path = Path(__file__).resolve().parent.parent / "projects.json"
    for project in json.loads(path.read_text(encoding="utf-8")):
        slug = project.pop("slug")
        Project.objects.using(schema_editor.connection.alias).get_or_create(
            slug=slug, defaults=project,
        )


class Migration(migrations.Migration):
    dependencies = [("portfolio", "0001_initial")]
    operations = [migrations.RunPython(load_projects, migrations.RunPython.noop)]
