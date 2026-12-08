from django.contrib import admin
from app_011_nested_serializers.models import *
# Register your models here.

@admin.register(author)
class authorAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'email', 'subject']
    search_fields = ['name', 'email', 'subject']

@admin.register(book)
class bookAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'author', 'release_date']
    search_fields = ['title', 'author__name', 'release_date']