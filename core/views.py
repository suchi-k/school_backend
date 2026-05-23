from django.shortcuts import render
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters, pagination, status, viewsets
from rest_framework.pagination import LimitOffsetPagination
from rest_framework.response import Response
from rest_framework.views import APIView

from school_backend.settings import BASE_DIR
from utils.common import (export_csv, export_df, failure_response,
                          success_response)

from .custom_filters import CustomStudentFilterBackend
from .custom_pagination import ExamplePagination, CustomPagination
from .models import Practice, Room, Section, Student, Subject
from .serializers import (PracticeSerializer, RoomSerializer,
                          SectionSerializer, StudentSerialzer,
                          SubjectSerialzer)

# Create your views here.

class RoomViewSet(viewsets.ModelViewSet):
    queryset = Room.objects.all()
    serializer_class = RoomSerializer

    ## overriding the list() function to format the API response structure
    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())

        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)

        serializer = self.get_serializer(queryset, many=True)
        return success_response(data=serializer.data, message="Rooms Retrieved Successfully")


class SectionViewSet(viewsets.ModelViewSet):
    queryset = Section.objects.all()
    serializer_class = SectionSerializer


class SubjectViewSet(viewsets.ModelViewSet):
    queryset = Subject.objects.all()
    serializer_class = SubjectSerialzer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    # filterset_fields = ['name']
    search_fields = ['name']

    ## overriding the list() function to format the API response structure
    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())

        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)

        serializer = self.get_serializer(queryset, many=True)
        return success_response(data=serializer.data)


class SubjectAPIView(APIView, CustomPagination):
    """ 
    API implemented just to showcase different ways of Pagination implementation.

    APIView does not implement Pagination automatically 
    We need to specify the pagination API logic explicitly 
    """
    page_size = 5

    def get(self, request):
        try:
            subjects = Subject.objects.all()
            
            paginated_objs = self.paginate_queryset(subjects, request, view=self)
            serializer = SubjectSerialzer(paginated_objs, many=True)
            return self.get_paginated_response(serializer.data)
        except Exception as e:
            return failure_response(message=str(e))
            

class SubjectExportAPIView(APIView):
    """ API helps us to export the Subject info to csv file format """

    def get(self, request, format=None):
        try:
            ## Fetching Student info
            subjects = Subject.objects.all()
            serializer = SubjectSerialzer(subjects, many=True)

            file_name = BASE_DIR / 'downloads/subject_info.csv'
            # E:\Suchi\GIT_Repos\school_backend\downloads\subject_info.csv
            columns = {"id":"S.No", "name":"Subject Name"}
            export_df(serializer.data, columns, file_name)
            return success_response(message="Subject Info exported Successfully")
        except Exception as e:
            return failure_response(message=str(e))
            

class StudentViewSet(viewsets.ModelViewSet):
    """ 
    Student Viewset API helps us to perform all kind of operations 
    1. Can apply CRUD activities on Student Model using this API
    2. Can also perform Filters on Student List based on Standard and Section filters
    3. Default Pagination class is applied from Rest_Framework settings from settings.py
    """
    queryset = Student.objects.all()
    serializer_class = StudentSerialzer
    filter_backends = (DjangoFilterBackend, )
    filterset_class = CustomStudentFilterBackend
    # pagination_class = ExamplePagination
    # http_method_names = ['post', 'get', 'put']

    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())

        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)

        serializer = self.get_serializer(queryset, many=True)
        return success_response(data=serializer.data)


class StudentExportAPIView(APIView):
    """ API helps us to export the Student info to csv file format """

    def get(self, request, format=None):
        try:
            ## Fetching Student info
            students = Student.objects.all()
            serializer = StudentSerialzer(students, many=True)

            file_name = BASE_DIR / 'downloads\\student_info.csv'
            columns = {"id":"S.No", "standard":"Class", "name":"Student Name", "age":"Age"}
            export_df(serializer.data, columns, file_name)
            return success_response(message="Student Info exported Successfully")
        except Exception as e:
            return failure_response(message=str(e))


class StudentListAPIView(APIView):
    """ 
    API implemented just to showcase the difference between 
    normal querying
    vs.
    Filter Backends on Student Model
    """
    def get(self, request):
        try:
            standard = request.query_params.get('standard')
            section = request.query_params.get('section')

            students = Student.objects.filter(standard__name=standard, 
                                                standard__section__name=section)
            serializer = StudentSerialzer(students, many=True)

            return success_response(data=serializer.data)
        except Exception as e:
            return failure_response(message=str(e))

class ParacticeListAPIView(viewsets.ModelViewSet):
    queryset = Practice.objects.all()
    serializer_class = PracticeSerializer