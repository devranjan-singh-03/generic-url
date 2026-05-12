from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def rinku(request):
    return HttpResponse('<h1> rinku singh is the captain of the kkr</h1>')
