from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('projects', '0002_project_skills'),
    ]

    operations = [
        migrations.AddField(
            model_name='project',
            name='detail',
            field=models.JSONField(blank=True, default=dict),
        ),
    ]
