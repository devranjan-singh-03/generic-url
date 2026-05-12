from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def msd(request):
    return HttpResponse('<h1> mahendra singh dhoni is the captain of the csk</h1>')

