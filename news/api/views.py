import os

from rest_framework.permissions import AllowAny
from rest_framework.viewsets import ModelViewSet

from news.api.serializers import NewsSerializer
from news.models import News


class NewsViewSet(ModelViewSet):
    serializer_class = NewsSerializer
    permission_classes = [AllowAny]
    queryset = News.objects.all()
