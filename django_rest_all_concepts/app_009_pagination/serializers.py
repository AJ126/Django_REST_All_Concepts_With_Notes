from rest_framework import serializers
from app_009_pagination.models import *

class MyPaginationModelSerializer(serializers.ModelSerializer):
    class Meta:
        model = MyPaginationModel
        fields = '__all__'