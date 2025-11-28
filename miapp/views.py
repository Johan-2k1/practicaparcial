from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def contacto (request):
    return render(request, 'contacto.html')
def turismo (request):
    return render(request, 'turismo.html')