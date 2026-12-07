from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from app_004_modelSerialization.models import *
from app_005_views.serializers import *
# Create your views here.
class testAPIView(APIView):
    def get(self, request, format=None):
        info = ['mahadev', 'shiv', 'parvati', 'vishu']
        return Response({'msg': 'welcome API view class', 'info': info})
    # Post method to create a new record
    def post(self, request):
        return Response({'msg': 'save information data'})
    # Put method to update a record based on the provided primary key (pk)
    def put(self, request, pk = None):
        return Response({'msg': 'update record'})
    # Patch method to partially update a record based on the provided primary key (pk)
    def patch(self, request, pk=None):
        return Response({'msg': 'Update records partially'})
    def delete(self, request, pk=None):
        return Response({'msg': 'delete records'})

#Dynamic API
class informationView(APIView):
    # Get method to retrieve information records based on the provided primary key (pk) or all records if no pk is provided
    def get(self, request):
        id = request.query_params.get('id', None)
        try:
            if id is not None:
                data = information.objects.get(id=id)
                serializer = informationSerializer(data)
            else:
                data = information.objects.all()
                serializer = informationSerializer(data, many=True)

            if serializer.data:
                return Response({'msg': 'Data is available', 'data': serializer.data})
            else:
                return Response({'msg': 'data is not present'})
        except information.DoesNotExist:
            return Response({'msg': 'Record not found'}, status=404)

        except Exception as e:
            return Response({'msg': 'Error while processing GET request','error': str(e)}, status=500)

    # Post method to create a new record
    def post(self, request):
        serializer = informationSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'msg':'Information data is saved'})
        return Response(serializer.errors, status=400)

    # Put method to update a record based on the provided primary key (pk)
    def put(self, request):
        pk = request.query_params.get('id', None)
        if pk is not None:
            obj = information.objects.get(id=pk)
            if obj:
                serializer = informationSerializer(obj, data=request.data)
                if serializer.is_valid():
                    serializer.save()
                    return Response({'msg': 'Information record updated successfully'})
                return Response(serializer.errors, status=400)
    
    # Patch method to partially update a record based on the provided primary key (pk)
    def patch(self, request):
        pk = request.query_params.get('id', None)
        if pk is not None:
            obj = information.objects.get(id=pk)
            if obj:
                serializer = informationSerializer(obj, data=request.data, partial=True)
                if serializer.is_valid():
                    serializer.save()
                    return Response({'msg': 'Information record partially updated successfully'})
                return Response(serializer.errors, status=400)
    
    # Delete method to delete a record based on the provided primary key (pk)
    def delete(self, request):
        pk = request.query_params.get('id', None)
        if pk is not None:
            obj = information.objects.get(id=pk)
            if obj:
                obj.delete()
                return Response({'msg': 'Information record deleted successfully'})
            return Response({'msg': 'Record not found'}, status=404)
        return Response({'msg': 'Please provide a valid record id'}, status=400)
        