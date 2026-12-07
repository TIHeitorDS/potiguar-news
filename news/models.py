from django.db import models
from django.utils import timezone


class News(models.Model):
    published_at = models.DateTimeField(default=timezone.now)
    title = models.CharField(max_length=100)
    subtitle = models.CharField(max_length=110)
    content = models.TextField()
    image = models.ImageField(upload_to="news/", blank=True, null=True)

    class Meta:
        verbose_name = "News"
        verbose_name_plural = "News"
        ordering = ["-published_at"]

    def __str__(self):
        return self.subtitle
