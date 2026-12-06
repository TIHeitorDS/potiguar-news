from datetime import timedelta

import pytest
from django.urls import reverse
from django.utils import timezone
from rest_framework.test import APIClient

from news.models import News


pytestmark = pytest.mark.django_db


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


def test_news_string_representation_and_default_publication_date(news_data):
    news = News.objects.create(**news_data)

    assert str(news) == news_data["title"]
    assert news.published_at is not None


def test_news_are_ordered_by_publication_date(news_data):
    older_news = News.objects.create(
        **news_data,
        published_at=timezone.now() - timedelta(days=1),
    )
    newer_news = News.objects.create(**{**news_data, "title": "Notícia mais recente"})

    assert list(News.objects.all()) == [newer_news, older_news]


def test_list_news_returns_newest_first_and_is_public(api_client, news_data):
    older_news = News.objects.create(
        **news_data,
        published_at=timezone.now() - timedelta(days=1),
    )
    newer_news = News.objects.create(**{**news_data, "title": "Notícia mais recente"})

    response = api_client.get(reverse("news-list"))

    assert response.status_code == 200
    assert [item["id"] for item in response.data] == [newer_news.id, older_news.id]


def test_create_news_sets_publication_date(api_client, news_data):
    response = api_client.post(reverse("news-list"), news_data, format="json")

    assert response.status_code == 201
    created_news = News.objects.get(pk=response.data["id"])
    assert created_news.title == news_data["title"]
    assert created_news.published_at is not None


@pytest.mark.parametrize("required_field", ["title", "subtitle", "content"])
def test_create_news_requires_all_content_fields(api_client, news_data, required_field):
    payload = {key: value for key, value in news_data.items() if key != required_field}

    response = api_client.post(reverse("news-list"), payload, format="json")

    assert response.status_code == 400
    assert required_field in response.data


@pytest.mark.parametrize(
    ("field", "maximum_length"),
    [("title", 100), ("subtitle", 110)],
)
def test_create_news_rejects_text_over_field_limit(
    api_client, news_data, field, maximum_length
):
    news_data[field] = "x" * (maximum_length + 1)

    response = api_client.post(reverse("news-list"), news_data, format="json")

    assert response.status_code == 400
    assert field in response.data


def test_retrieve_news(api_client, news_data):
    news = News.objects.create(**news_data)

    response = api_client.get(reverse("news-detail", args=[news.id]))

    assert response.status_code == 200
    assert response.data["id"] == news.id
    assert response.data["title"] == news.title


def test_patch_news_updates_only_sent_fields(api_client, news_data):
    news = News.objects.create(**news_data)

    response = api_client.patch(
        reverse("news-detail", args=[news.id]),
        {"subtitle": "Subtítulo atualizado"},
        format="json",
    )

    news.refresh_from_db()
    assert response.status_code == 200
    assert news.subtitle == "Subtítulo atualizado"
    assert news.title == news_data["title"]
    assert news.content == news_data["content"]


def test_put_news_replaces_news_fields(api_client, news_data):
    news = News.objects.create(**news_data)
    replacement = {
        "title": "Título substituído",
        "subtitle": "Novo subtítulo",
        "content": "Novo conteúdo.",
    }

    response = api_client.put(
        reverse("news-detail", args=[news.id]),
        replacement,
        format="json",
    )

    news.refresh_from_db()
    assert response.status_code == 200
    assert news.title == replacement["title"]
    assert news.subtitle == replacement["subtitle"]
    assert news.content == replacement["content"]


def test_delete_news_removes_record(api_client, news_data):
    news = News.objects.create(**news_data)

    response = api_client.delete(reverse("news-detail", args=[news.id]))

    assert response.status_code == 204
    assert not News.objects.filter(pk=news.id).exists()
