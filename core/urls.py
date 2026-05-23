from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import (ParacticeListAPIView, RoomViewSet, SectionViewSet,
                    StudentExportAPIView, StudentListAPIView, StudentViewSet,
                    SubjectAPIView, SubjectExportAPIView, SubjectViewSet)

router = DefaultRouter()
router.register('rooms', RoomViewSet, basename="rooms")
router.register('subjects', SubjectViewSet, basename="subjects")
router.register('students', StudentViewSet, basename="students")
router.register('sections', SectionViewSet, basename='sections')

urlpatterns = [
    path('', include(router.urls)),
    path('get/students', StudentListAPIView.as_view(), name='student-list'),
    path('drf/subjects', SubjectAPIView.as_view(), name='subjects-apiview'),
    path('students/export', StudentExportAPIView.as_view(), name='student-export'),
    path('subjects/export', SubjectExportAPIView.as_view(), name='subject-export'),
    path('practices',ParacticeListAPIView.as_view({'get':'list'}),name='practices'),
]

