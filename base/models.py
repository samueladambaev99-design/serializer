from django.db import models


class Book(models.Model):
    title = models.CharField(max_length=190, verbose_name="название книги")
    author = models.CharField(max_length=190, verbose_name="автор книги")
    description = models.TextField(verbose_name="описание книги")
    price = models.IntegerField(verbose_name="цена книги")
    published_date = models.IntegerField(verbose_name="дата публикации")
    created_at = models.DateField(verbose_name="дата создания")