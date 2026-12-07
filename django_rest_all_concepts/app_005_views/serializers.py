from rest_framework import serializers
from app_004_modelSerialization.models import *

class informationSerializer(serializers.ModelSerializer):
    class Meta:
        model = information
        fields = '__all__'