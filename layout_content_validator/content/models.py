# content/models.py
from django.db import models

class Content(models.Model):
    title = models.CharField(max_length=255)
    image_url = models.URLField(blank=True, null=True)
    video_url = models.URLField(blank=True, null=True)
    duration_seconds = models.PositiveIntegerField(blank=True, null=True)  # For videos
    size_kb = models.PositiveIntegerField(blank=True, null=True)  # Optional size limit
    priority = models.IntegerField(default=0)
    view_count = models.IntegerField(default=0)
    publish_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
