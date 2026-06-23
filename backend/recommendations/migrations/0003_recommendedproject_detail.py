from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('recommendations', '0002_alter_recommendedproject_options_and_more'),
    ]

    operations = [
        migrations.AddField(
            model_name='recommendedproject',
            name='detail',
            field=models.JSONField(blank=True, default=dict),
        ),
    ]
