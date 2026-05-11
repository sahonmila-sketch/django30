from django.shortcuts import render
from django.http import HttpResponse    
 
def koi(request):
    return HttpResponse("Hello, world. You're at the koi index.")      
def koi2(request):
    return HttpResponse("Hello, world. You're at the koi2 index.")
def koi3(request):
    return HttpResponse("Hello, world. You're at the koi3 index.")

# Create your views here.
