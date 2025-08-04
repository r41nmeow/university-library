from django.shortcuts import render, HttpResponse
import bdlib
from .models import libBD

def main(request):
    return render(request, 'bdlib/main.html')

def about(request):
    return render(request, 'bdlib/about.html')

def library(request):
    lib= libBD.objects.all()
    return render(request, 'bdlib/lib.html', {'lib' : lib})




