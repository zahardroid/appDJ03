from django.contrib import admin
from .models import Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    """Административная панель для управления постами"""
    
    list_display = ('title', 'author', 'created_date', 'published_date')
    list_filter = ('created_date', 'published_date', 'author')
    search_fields = ('title', 'text', 'author')
    date_hierarchy = 'published_date'
    ordering = ('-published_date', '-created_date')
    
    fieldsets = (
        ('Основная информация', {
            'fields': ('title', 'text', 'author')
        }),
        ('Даты', {
            'fields': ('created_date', 'published_date'),
            'classes': ('collapse',)
        }),
    )
    
    readonly_fields = ('created_date',)
