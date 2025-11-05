from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def saludo(request):
    return render(request,"1-index.html")

def futbol(request):
    return render(request,"2-index.html")

def basquet(request):
    return render(request,"3-index.html")

def objeto(request):
    return HttpResponse("tijera")
    
def primeraVista(request):
    return render(request,"4-index.html")
