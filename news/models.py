from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse


class News(models.Model):
    """Новость компании."""
    title = models.CharField('Заголовок', max_length=200)
    content = models.TextField('Содержание')
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        verbose_name='Автор',
        related_name='news',
    )
    pub_date = models.DateTimeField('Дата публикации', auto_now_add=True)
    image = models.ImageField(
        'Изображение',
        upload_to='news_images/',
        blank=True,
        null=True,
    )

    class Meta:
        verbose_name = 'Новость'
        verbose_name_plural = 'Новости'
        ordering = ['-pub_date']  # новые сверху

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('news_detail', args=[self.pk])

    def short_content(self, length=180):
        """Короткий анонс для списка новостей (без полного текста)."""
        if len(self.content) <= length:
            return self.content
        return self.content[:length].rstrip() + '…'


class Comment(models.Model):
    """Комментарий пользователя к новости."""
    news = models.ForeignKey(
        News,
        on_delete=models.CASCADE,
        verbose_name='Новость',
        related_name='comments',
    )
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        verbose_name='Пользователь',
        related_name='comments',
    )
    text = models.TextField('Текст комментария')
    created_at = models.DateTimeField('Дата создания', auto_now_add=True)
    is_active = models.BooleanField('Опубликован', default=True)

    class Meta:
        verbose_name = 'Комментарий'
        verbose_name_plural = 'Комментарии'
        ordering = ['created_at']  # старые сверху, как в обсуждении

    def __str__(self):
        return f'{self.user.username} — {self.news.title[:30]}'
