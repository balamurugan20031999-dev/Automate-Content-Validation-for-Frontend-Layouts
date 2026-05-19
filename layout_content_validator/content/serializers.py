# content/serializers.py
from rest_framework import serializers
from .models import Content

class ContentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Content

        fields = [
            "id",
            "title",
            "image_url",
            "video_url",
            "duration_seconds",
            "size_kb",
            "priority",
            "view_count",
            "publish_date"
        ]
