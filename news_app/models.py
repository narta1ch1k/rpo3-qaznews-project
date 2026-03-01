from django.db import models


class Category(models.Model):
    name = models.CharField("Категория атауы", max_length=100)

    def __str__(self):
        return self.name


class Post(models.Model):
    title = models.CharField("Заголовок новости", max_length=255)
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        verbose_name="Категория"
    )
    description = models.TextField("Описание")
    image_url = models.CharField("URL Ссылка фотографий", max_length=500)
    created_at = models.DateTimeField(
        "Время и день публикаций",
        auto_now_add=True
    )

    def __str__(self):
        return self.title

class ADV (models.Model):
    name =  models.CharField("Название компаний", max_length=255, default="Company name")
    image_url = models.CharField("Ссылка URL", max_length=500)

    def __str__(self):
        return self.name