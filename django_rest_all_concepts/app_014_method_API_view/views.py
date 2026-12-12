from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response

# Create your views here.
@api_view(['GET'])
def get_author(request):
    data = [{'name': 'shiv', 'address':'kailash parvat'}, {'name':'parvati', 'address':' kailash parvat'}]
    return Response(data)

@api_view(['GET','POST'])
def nameView(request):
    name = request.query_params.get('name')
    return Response({'name is': name})