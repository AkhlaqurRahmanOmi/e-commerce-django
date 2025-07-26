from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def say_hello(request):
    x=7
    y=8
    return HttpResponse("Hello, World!")