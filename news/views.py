from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db.models import Q

from .models import News
from .forms import RegisterForm, CommentForm


def home(request):
    """Главная страница: последние 3 новости + информация о сайте."""
    latest_news = News.objects.all()[:3]
    return render(request, 'news/home.html', {'latest_news': latest_news})


def contacts(request):
    """Страница контактов с информацией о компании."""
    return render(request, 'news/contacts.html')


def news_list(request):
    """Лента новостей: поиск по названию + сортировка по дате."""
    query = request.GET.get('q', '').strip()
    order = request.GET.get('order', 'new')  # new = новые сверху, old = старые сверху

    qs = News.objects.all()
    if query:
        qs = qs.filter(Q(title__icontains=query))

    qs = qs.order_by('pub_date' if order == 'old' else '-pub_date')

    context = {
        'news_list': qs,
        'query': query,
        'order': order,
        # ссылка для кнопки-переключателя сортировки
        'toggle_order': 'old' if order == 'new' else 'new',
    }
    return render(request, 'news/news_list.html', context)


def news_detail(request, pk):
    """Полная новость + комментарии + форма добавления комментария."""
    news = get_object_or_404(News, pk=pk)
    comments = news.comments.filter(is_active=True)
    form = CommentForm()

    if request.method == 'POST':
        if not request.user.is_authenticated:
            return redirect('login')
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.news = news
            comment.user = request.user
            comment.save()
            return redirect('news_detail', pk=news.pk)

    context = {
        'news': news,
        'comments': comments,
        'form': form,
    }
    return render(request, 'news/news_detail.html', context)


def register(request):
    """Регистрация нового пользователя с автоматическим входом."""
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = RegisterForm()
    return render(request, 'registration/register.html', {'form': form})
