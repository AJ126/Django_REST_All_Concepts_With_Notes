from django.contrib import admin
from app_009_pagination.models import *

# Register your models here.
@admin.register(MyPaginationModel)
class MyPaginationModelAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'description', 'created_at', 'updated_at')
    search_fields = ('name', 'description')
    list_filter = ('created_at', 'updated_at')