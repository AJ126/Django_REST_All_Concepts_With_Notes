from rest_framework import serializers
from app_006_viewSet.models import myViewSetModel

class myViewSetModelSerializer(serializers.ModelSerializer):
    class Meta:
        model = myViewSetModel
        fields = '__all__'