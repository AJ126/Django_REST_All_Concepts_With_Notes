from django.contrib import admin

from app_007_mixins.models import MyModel

# Register your models here.
@admin.register(MyModel)
class MyModelAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'description')
    search_fields = ('name', 'description')