from django.db import models


class Review(models.Model):
    place_key = models.CharField("Ключ места", max_length=64, db_index=True)
    place_name = models.CharField("Место", max_length=255, blank=True)
    author = models.CharField("Автор", max_length=40)
    rating = models.PositiveSmallIntegerField("Оценка")
    text = models.TextField("Текст", blank=True, max_length=1000)
    photo = models.ImageField("Фото", upload_to="reviews/%Y/%m/", blank=True, null=True)
    created = models.DateTimeField("Создан", auto_now_add=True)

    class Meta:
        ordering = ["-created"]
        verbose_name = "Отзыв"
        verbose_name_plural = "Отзывы"

    def __str__(self):
        return f"{self.place_name or self.place_key}: {self.rating}★ — {self.author}"
