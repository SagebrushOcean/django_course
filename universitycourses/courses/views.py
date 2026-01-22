from rest_framework.viewsets import ModelViewSet
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import University, Course, UniversityCourse
from .serializers import UniversitySerializer, CourseSerializer, UniversityCourseSerializer


class UniversityViewSet(ModelViewSet):
    queryset = University.objects.order_by("-id")  # сортировка по -id для пагинации
    serializer_class = UniversitySerializer  #  сериализатор
    http_method_names = ["get", "delete", "post", "patch"]   # разрешенные методы
    filter_backends = [DjangoFilterBackend, SearchFilter]  # доступные действия
    search_fields = ["name"]  # поля для поиска
    filterset_fields = {  # поля и суффиксы для фильтрации
        "id": ["in"],
        "name": ["exact", "contains"],
    }

    @action(detail=True, methods=['get'], url_path="courses",
            url_name="view-courses")
    def view_courses(self, request, pk=None):
        university = self.get_object()
        university_serializer = UniversitySerializer(university)
        university_data = university_serializer.data
        return Response(university_data["courses"], status=200)

    @action(detail=True, methods=['get'], url_path="course-stats",
            url_name="view-course-stats")
    def view_course_stats(self, request, pk=None):
        university = self.get_object()
        university_serializer = UniversitySerializer(university)
        university_data = university_serializer.data
        average_duration = 0
        for course in university_data["courses"]:
            average_duration += course["duration_weeks"]
        return Response({"total_courses": len(university_data["courses"]), "average_duration": average_duration/len(university_data["courses"])}, status=200)

class CourseViewSet(ModelViewSet):
    queryset = Course.objects.order_by("-id")  #сортировка по -id для пагинации
    serializer_class = CourseSerializer  # сериализатор
    http_method_names = ["get", "delete", "post", "patch"]  # разрешенные методы
    filter_backends = [DjangoFilterBackend, SearchFilter]  # доступные действия
    search_fields = ["title"]
    filterset_fields = {  # поля и суффиксы для фильтрации
        "id": ["in"],
        "title": ["exact", "contains"],
    }

class UniversityCourseViewSet(ModelViewSet):
    queryset = UniversityCourse.objects.order_by("-id")  # сортировка по -id для пагинации
    serializer_class = UniversityCourseSerializer  # сериализатор
    http_method_names = ["get", "delete", "post", "patch"]  # разрешенные методы
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]  # доступные действия
    search_fields = ["course__title", "university__name"]  # поля для поиска
    ordering_fields = ["duration_weeks"]  # поля для сортировки
    filterset_fields = {  # поля и суффиксы для фильтрации
        "id": ["in"],
        "course__title": ["exact", "contains"],
        "university__name": ["exact", "contains"],
        "semester": ["exact", "contains"],
        "duration_weeks": ["gte", "lte"]
    }
