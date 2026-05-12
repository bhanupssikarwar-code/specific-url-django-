from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def captain(request):
    return HttpResponse('<h1>rcb captain is Virat Kholi</h1>')


def vicecaptain(request):
    return HttpResponse('<h1>csk captain is Rajat patidar</h1>')
