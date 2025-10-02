from django.shortcuts import render
from django.shortcuts import reverse

# Create your views here.
def home(request):
    return render(request,"navbar.html")

def saran (request):
    return render(request,"saran.html")