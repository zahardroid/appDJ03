# Generated manually

from django.db import migrations, models
import django.utils.timezone


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='Post',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(help_text='Введите заголовок новости', max_length=200, verbose_name='Заголовок')),
                ('text', models.TextField(help_text='Введите текст новости', verbose_name='Текст новости')),
                ('author', models.CharField(help_text='Введите имя пользователя, который публикует новость', max_length=100, verbose_name='Имя автора')),
                ('created_date', models.DateTimeField(default=django.utils.timezone.now, help_text='Дата и время создания новости', verbose_name='Дата создания')),
                ('published_date', models.DateTimeField(blank=True, help_text='Дата и время публикации новости', null=True, verbose_name='Дата публикации')),
            ],
            options={
                'verbose_name': 'Пост',
                'verbose_name_plural': 'Посты',
                'ordering': ['-published_date', '-created_date'],
            },
        ),
    ]

