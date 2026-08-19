from django.db import migrations


def seed_arabic_language(apps, schema_editor):
    Language = apps.get_model("core", "Language")
    Language.objects.update_or_create(
        code="ar",
        defaults={
            "name": "العربية",
            "sort_order": 2,
        },
    )


def remove_arabic_language(apps, schema_editor):
    Language = apps.get_model("core", "Language")
    Language.objects.filter(code="ar").delete()


class Migration(migrations.Migration):
    dependencies = [("core", "0037_historicaluser_is_superuser_user_is_superuser_and_more")]

    operations = [migrations.RunPython(seed_arabic_language, remove_arabic_language)]
