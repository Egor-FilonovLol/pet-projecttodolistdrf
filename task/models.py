from django.db import models
from django.contrib.auth.models import User


class Author(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    postion_in_company = models.CharField(max_length=255,
                                          blank=False,
                                          verbose_name='грейд')
    bio = models.TextField(blank=True,
                           verbose_name='о себе')
    birth = models.DateField(blank=True)

    def __str__(self):
        return f"Имя Пользователя:{self.user.first_name}, Фамилия пользователя: {self.user.last_name}" or 'Ничего не вернуло'

    class Meta:
        verbose_name = 'Автор'
        verbose_name_plural = 'Авторы'


class Task(models.Model):
    title = models.CharField(max_length=255,
                             blank=False,
                             verbose_name='название')
    description = models.TextField(
                                   blank=False,
                                   verbose_name='описание')
    completed = models.BooleanField(default=False)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    published_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Задание'
        verbose_name_plural = 'Задания'
