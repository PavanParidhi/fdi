from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('employer_app', '0054_supportuser_is_online_supportuser_last_activity_and_more'),
    ]

    operations = [
        migrations.AddField(
            model_name='assessment',
            name='total_time_display',
            field=models.CharField(max_length=16, blank=True, null=True),
        ),
    ]


