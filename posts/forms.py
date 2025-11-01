from django import forms
from .models import Post


class PostForm(forms.ModelForm):
    """Форма для создания и редактирования постов"""
    
    class Meta:
        model = Post
        fields = ('title', 'text', 'author')
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Введите заголовок новости'
            }),
            'text': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 10,
                'placeholder': 'Введите текст новости'
            }),
            'author': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Введите ваше имя'
            }),
        }
        labels = {
            'title': 'Заголовок',
            'text': 'Текст новости',
            'author': 'Ваше имя',
        }

