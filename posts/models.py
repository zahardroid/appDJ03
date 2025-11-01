from django.db import models
from django.utils import timezone


class Post(models.Model):
    """Модель для хранения постов/новостей"""
    
    title = models.CharField(
        max_length=200,
        verbose_name='Заголовок',
        help_text='Введите заголовок новости'
    )
    
    text = models.TextField(
        verbose_name='Текст новости',
        help_text='Введите текст новости'
    )
    
    author = models.CharField(
        max_length=100,
        verbose_name='Имя автора',
        help_text='Введите имя пользователя, который публикует новость'
    )
    
    created_date = models.DateTimeField(
        default=timezone.now,
        verbose_name='Дата создания',
        help_text='Дата и время создания новости'
    )
    
    published_date = models.DateTimeField(
        blank=True,
        null=True,
        verbose_name='Дата публикации',
        help_text='Дата и время публикации новости'
    )
    
    class Meta:
        verbose_name = 'Пост'
        verbose_name_plural = 'Посты'
        ordering = ['-published_date', '-created_date']
    
    def publish(self):
        """Публикует пост, устанавливая дату публикации"""
        self.published_date = timezone.now()
        self.save()
    
    def __str__(self):
        """Возвращает строковое представление поста"""
        return self.title
