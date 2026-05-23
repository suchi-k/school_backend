import csv

import pandas as pd
from django.http import HttpResponse
from rest_framework import status
from rest_framework.response import Response


def success_response(data=None, message=None):
    return Response({"data":data, "message":message}, status=status.HTTP_200_OK)

def failure_response(data=None, message=None):
    return Response({"data":data, "message":message}, status=status.HTTP_400_BAD_REQUEST)

def export_csv(data, field_names, file_name):
    """ Function helps to download the input data to csv format using csv module """
    
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = f'attachment; filename={file_name}'
    
    writer = csv.DictWriter(response, fieldnames=field_names)
    writer.writeheader()

    for obj in data:
        writer.writerow(obj)
    
    return response

def export_df(data, columns, file_name):
    """ Function helps to export the data to csv format using pandas module """

    df = pd.DataFrame(data)
    df.rename(columns=columns, inplace=True)
    df.to_csv(file_name, index=False)


