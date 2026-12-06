import pytest
from rest_framework.test import APIClient


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def news_data():
    return {
        "title": "Notícia de teste",
        "subtitle": "Subtítulo da notícia",
        "content": "Conteúdo completo da notícia.",
    }
