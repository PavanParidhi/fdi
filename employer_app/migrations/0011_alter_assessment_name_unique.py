from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('employer_app', '0010_alter_question_question_type'),
    ]

    operations = [
        migrations.AlterField(
            model_name='assessment',
            name='name',
            field=models.CharField(max_length=255),
        ),
    ]
