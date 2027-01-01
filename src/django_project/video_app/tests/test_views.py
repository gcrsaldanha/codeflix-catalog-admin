from uuid import UUID, uuid4

import pytest
from rest_framework import status
from rest_framework.test import APIClient

from src.core.category.domain.category import Category
from src.core.genre.domain.genre import Genre
from src.django_project.category_app.repository import DjangoORMCategoryRepository
from src.django_project.genre_app.repository import DjangoORMGenreRepository


@pytest.fixture
def category_movie() -> Category:
    return Category(
        name="Movie",
        description="Movie description",
    )


@pytest.fixture
def category_repository() -> DjangoORMCategoryRepository:
    return DjangoORMCategoryRepository()


@pytest.fixture
def genre_drama(category_movie: Category) -> Genre:
    return Genre(
        name="Drama",
        is_active=True,
        categories={category_movie.id},
    )


@pytest.fixture
def genre_repository() -> DjangoORMGenreRepository:
    return DjangoORMGenreRepository()


@pytest.fixture
def video_data() -> dict:
    return {
        "title": "The Godfather",
        "description": "A mafia family story",
        "launch_year": 1972,
        "duration": "175.00",
        "opened": True,
        "rating": "AGE_18",
    }


@pytest.mark.django_db
class TestCreateAPI:
    def test_when_request_data_is_valid_then_create_video(
        self,
        video_data: dict,
        category_movie: Category,
        category_repository: DjangoORMCategoryRepository,
        genre_drama: Genre,
        genre_repository: DjangoORMGenreRepository,
    ) -> None:
        category_repository.save(category_movie)
        genre_repository.save(genre_drama)

        url = "/api/videos/"
        data = {
            **video_data,
            "categories": [category_movie.id],
            "genres": [genre_drama.id],
        }
        response = APIClient().post(url, data=data)

        assert response.status_code == status.HTTP_201_CREATED
        assert UUID(response.data["id"])

    def test_when_related_categories_do_not_exist_then_return_400(
        self,
        video_data: dict,
    ) -> None:
        url = "/api/videos/"
        data = {
            **video_data,
            "categories": [uuid4()],
        }
        response = APIClient().post(url, data=data)

        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert response.data == {"error": "Invalid categories"}
