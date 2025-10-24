from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def arquivo(request, nome, ext):
    return HttpResponse(f"Arquivo recebido: {nome}.{ext}")
