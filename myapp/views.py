from django.shortcuts import render,redirect # type: ignore
from .models import *
# Create your views here.
def home(request):
    return render(request,'home.html')
def index(request):
    return render(request,'index.html')