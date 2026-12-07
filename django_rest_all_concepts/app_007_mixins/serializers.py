from rest_framework import serializers
from app_007_mixins.models import *

class MyModelSerializer(serializers.ModelSerializer):
    class Meta:
        model = MyModel
        fields = '__all__'
