from django.contrib import admin
from app_006_viewSet.models import myViewSetModel

# Register your models here.
@admin.register(myViewSetModel)
class myViewSetModelAdmin(admin.ModelAdmin):
    search_fields = ('name', 'phone', 'age')
    list_display = ('name', 'phone', 'age')
