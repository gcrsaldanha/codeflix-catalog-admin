from src.core.video.application.use_cases.exceptions import InvalidVideo
from src.core.video.infra.in_memory_video_repository import InMemoryVideoRepository
from src.core.cast_member.infra.in_memory_cast_member_repository import (
    InMemoryCastMemberRepository,
)
from uuid import UUID

from rest_framework import viewsets
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.status import (
    HTTP_200_OK,
    HTTP_204_NO_CONTENT,
    HTTP_404_NOT_FOUND,
    HTTP_201_CREATED,
    HTTP_400_BAD_REQUEST,
)

from src.core.video.application.use_cases.create_video_without_media import (
    CreateVideoWithoutMedia,
)
from src.django_project.category_app.repository import DjangoORMCategoryRepository
from src.core.video.infra.in_memory_video_repository import InMemoryVideoRepository
from src.django_project.genre_app.repository import DjangoORMGenreRepository
from src.django_project.video_app.serializers import (
    CreateVideoWithoutMediaInputSerializer,
    CreateVideoWithoutMediaOutputSerializer,
)


class VideoViewSet(viewsets.ViewSet):
    def list(self, request: Request) -> Response:
        raise NotImplementedError()

    def create(self, request: Request) -> Response:
        serializer = CreateVideoWithoutMediaInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        use_case = CreateVideoWithoutMedia(
            video_repository=InMemoryVideoRepository(),     # Usando InMemory, pois não há implementação do Django ORM para vídeos
            category_repository=DjangoORMCategoryRepository(),
            genre_repository=DjangoORMGenreRepository(),
            cast_member_repository=InMemoryCastMemberRepository(),
        )
        try:
            output = use_case.execute(
                CreateVideoWithoutMedia.Input(**serializer.validated_data)
            )
        except Exception as error:
            return Response(
                status=HTTP_400_BAD_REQUEST,
                data={"error": str(error)},
            )

        return Response(
            status=HTTP_201_CREATED,
            data=CreateVideoWithoutMediaOutputSerializer(output).data,
        )

    def destroy(self, request: Request, pk: UUID = None):
        raise NotImplementedError()

    def update(self, request: Request, pk: UUID = None):
        raise NotImplementedError()
