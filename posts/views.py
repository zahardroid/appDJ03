from django.shortcuts import render, redirect
from django.utils import timezone
from django.db.models import Count
from .models import Post
from .forms import PostForm


def post_list(request):
    """Отображает список всех опубликованных постов с улучшенным дизайном"""
    posts = Post.objects.filter(published_date__lte=timezone.now()).order_by('-published_date')
    latest_posts = posts[:3]  # Последние 3 новости для главной страницы
    total_posts = posts.count()
    return render(request, 'posts/post_list.html', {
        'posts': posts,
        'latest_posts': latest_posts,
        'total_posts': total_posts
    })


def post_detail(request, pk):
    """Отображает детальную информацию о конкретном посте"""
    post = Post.objects.get(pk=pk)
    return render(request, 'posts/post_detail.html', {'post': post})


def post_new(request):
    """Создает новый пост"""
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.POST.get('author', 'Анонимный пользователь')
            post.published_date = timezone.now()
            post.save()
            return redirect('post_detail', pk=post.pk)
    else:
        form = PostForm()
    return render(request, 'posts/post_edit.html', {'form': form})


def about(request):
    """Страница 'О нас' с информацией о сайте"""
    return render(request, 'posts/about.html')


def contacts(request):
    """Страница 'Контакты' с контактной информацией"""
    return render(request, 'posts/contacts.html')


def archive(request):
    """Страница архива со статистикой и всеми новостями"""
    posts = Post.objects.filter(published_date__isnull=False).order_by('-published_date')
    total_posts = posts.count()
    
    # Статистика по авторам
    authors_stats = Post.objects.values('author').annotate(
        count=Count('id')
    ).order_by('-count')[:10]
    
    # Новости по месяцам
    monthly_posts = {}
    for post in posts:
        month_key = post.published_date.strftime('%Y-%m')
        if month_key not in monthly_posts:
            monthly_posts[month_key] = []
        monthly_posts[month_key].append(post)
    
    return render(request, 'posts/archive.html', {
        'posts': posts,
        'total_posts': total_posts,
        'authors_stats': authors_stats,
        'monthly_posts': monthly_posts
    })
