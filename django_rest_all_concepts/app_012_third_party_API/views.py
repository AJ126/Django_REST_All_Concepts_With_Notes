from django.shortcuts import render
import requests

# Create your views here.
def getData(request):
    url = 'https://dummyjson.com/products?utm_source=chatgpt.com'
    response = requests.get(url)
    print('response', response)
    data = response.json()
    print('data', data)
    return render(request, 'testapi.html', {'data':data})