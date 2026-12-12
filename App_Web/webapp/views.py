from django.http import HttpResponse
from django.shortcuts import render

from personas.models import Persona, Domicilio


# Create your views here.
def Bienvenido(request):
    no_personas = Persona.objects.count()
    personas = Persona.objects.all() #queryset: conjunto de objetos
    context = {'no_personas': no_personas,
               'todas_personas': personas}
    return render (request,'bienvenido.html',context)

#-------------------------------------------DOMICILIO------------------------------------------------

def BienvenidoDomicilio(request):
     no_domicilios = Domicilio.objects.count()
     domicilios = Domicilio.objects.all() #queryset: conjunto de objetos
     context = {'no_domicilios': no_domicilios,
                'todas_domicilios': domicilios}
     return render (request,'bienvenidoDomicilio.html',context)
