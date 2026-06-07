from django.http import HttpResponse
from django.shortcuts import render
def About(request):
    return render(request,'page/about.html')

