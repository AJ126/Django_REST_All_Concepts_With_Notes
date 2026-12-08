from rest_framework import serializers
from app_011_nested_serializers.models import *

class bookSerializer(serializers.ModelSerializer):
    class Meta:
        model = book
        fields = '__all__'

class authorSerializer(serializers.ModelSerializer):
    books_by_author = bookSerializer(many=True, read_only=True)

    class Meta:
        model = author
        fields = '__all__'