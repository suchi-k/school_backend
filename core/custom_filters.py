from django_filters import rest_framework as filters

from core.models import Student


class CustomStudentFilterBackend(filters.FilterSet):
    """ Custom Filter Backend helps to filter Students Model based on input standard and section """
    standard = filters.CharFilter(field_name='standard__name', lookup_expr='icontains')
    section = filters.CharFilter(field_name='standard__section__name', lookup_expr='icontains')

    class Meta:
        model = Student
        fields = ('standard', 'section', )