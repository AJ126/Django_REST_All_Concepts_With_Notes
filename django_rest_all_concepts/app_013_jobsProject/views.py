from django.shortcuts import render
from django.core.paginator import Paginator, PageNotAnInteger, EmptyPage
from app_013_jobsProject.models import *

# Create your views here.

def index(request):
    return render(request, 'app_013_jobsProject/index.html')

def display_jobs(request, city, template_name):
    jobs_list = Jobs.objects.filter(city=city).order_by('-date')
    paginator = Paginator(jobs_list, 5)
    page_number = request.GET.get('page')
    try:
        jobs_list = paginator.page(page_number)
    except PageNotAnInteger:
        jobs_list = paginator.page(1)
    except EmptyPage:
        jobs_list = paginator.page(paginator.num_pages)
    return render(request, template_name,{'jobs_list': jobs_list})


def hydjobs1(request):
    return display_jobs(request, 'Hyderabad', 'app_013_jobsProject/hydjobs.html')


def blorejobs(request):
    return display_jobs(request, 'Bangalore', 'app_013_jobsProject/blorejobs.html')

def punejobs(request):
    return display_jobs(request, 'Pune', 'app_013_jobsProject/punejobs.html')


def chennaijobs(request):
    return display_jobs(request, 'Chennai', 'app_013_jobsProject/chennaijobs.html')
