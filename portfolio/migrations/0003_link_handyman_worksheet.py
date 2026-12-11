from django.db import migrations


WORKSHEET_URL = (
    "https://docs.google.com/spreadsheets/d/"
    "10MpFIoLZQ68ftz450dxyFUyCAk2FyHz1ViZjeI_Z1bo/edit#gid=302844884"
)


def link_worksheet(apps, schema_editor):
    Project = apps.get_model("portfolio", "Project")
    Project.objects.using(schema_editor.connection.alias).filter(
        slug="ace-handyman", demo_url="",
    ).update(demo_url=WORKSHEET_URL)


def unlink_worksheet(apps, schema_editor):
    Project = apps.get_model("portfolio", "Project")
    Project.objects.using(schema_editor.connection.alias).filter(
        slug="ace-handyman", demo_url=WORKSHEET_URL,
    ).update(demo_url="")


class Migration(migrations.Migration):
    dependencies = [("portfolio", "0002_seed_projects")]
    operations = [migrations.RunPython(link_worksheet, unlink_worksheet)]
