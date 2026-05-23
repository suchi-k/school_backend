from rest_framework import pagination
from rest_framework.response import Response

class ExamplePagination(pagination.PageNumberPagination):       
    page_size = 5

class CustomPagination(pagination.PageNumberPagination):
    """ Custom Pagination class helps to re-factor the API Reposne Structure """
    def get_paginated_response(self, data):
        return Response({
            'links': {
                'next': self.get_next_link(),
                'previous': self.get_previous_link()
            },
            'count': self.page.paginator.count,
            'results': data
        })