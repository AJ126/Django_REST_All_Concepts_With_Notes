from django.contrib import admin
from .models import Jobs

# Register your models here.
class JobsAdmin(admin.ModelAdmin):
    list_display = ['id', 'date', 'city', 'company', 'title', 'eligibility', 'email', 'phonenumber',]
    list_filter = ('city', 'date')
    search_fields = ('company', 'title', 'city', 'email')
    ordering = ('-date',)
    list_per_page = 10

admin.site.register(Jobs, JobsAdmin)