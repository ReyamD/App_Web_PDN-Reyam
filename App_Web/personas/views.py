from django.forms import modelform_factory
from django.shortcuts import render, redirect
from personas.models import Persona, Domicilio


# Create your views here.
def detallePersonas(request,id):
    personas = Persona.objects.get(pk=id)
    context = {'personas':personas}
    return render(request,'personas/detalle.html',context)

PersonaForm =modelform_factory(Persona,exclude=[])

def nuevaPersona(request):
    if request.method == 'POST': #fase2
        formaPersona = PersonaForm(request.POST)
        if formaPersona.is_valid():
            formaPersona.save()
            return redirect('inicio')
        else:
            return render(request,'personas/nuevo.html',{'formaPersona':formaPersona})

    else: #fase1 id request.method == 'GET'
        formaPersona = PersonaForm() #Crear instancia de formulario vacia
        return render(request,'personas/nuevo.html',{'formaPersona':formaPersona})

def editarPersona(request,id):
    if request.method == 'POST': #fase 2, el form esta editado,y tiene que ser validado
        persona = Persona.objects.get(pk=id)
        formaPersona = PersonaForm(request.POST,instance=persona) #() llenalo con la info de la persona
        if formaPersona.is_valid():
            formaPersona.save()
            return redirect('inicio')
        else:
            return render(request,'personas/editar.html',{'formaPersona':formaPersona})

    else: #fase 1 pide el formulario lleno con lo que hay en BD
        persona = Persona.objects.get(pk=id) #obteniendo la info de la persona con primary key "id"
        formaPersona = PersonaForm(instance=persona) #form lleno con la info de la persona
        return render(request,'personas/editar.html',{'formaPersona':formaPersona})

def eliminarPersona(request,id):
    persona = Persona.objects.get(pk=id)
    persona.delete()
    return redirect('inicio')
#-----------------------------------------------DOMICILIO-------------------------------------------

def detalleDomicilio(request,id):
    domicilios = Domicilio.objects.get(pk=id)
    context = {'domicilios':domicilios}
    return render(request,'domicilios/detalleDomicilio.html',context)

DomicilioForm =modelform_factory(Domicilio,exclude=[])

def nuevaDomicilio(request):
    if request.method == 'POST': #fase2
        formaDomicilio = DomicilioForm(request.POST)
        if formaDomicilio.is_valid():
            formaDomicilio.save()
            return redirect('inicioDomicilio')
        else:
            return render(request,'domicilios/nuevoDomicilio.html',{'formaDomicilio':formaDomicilio})

    else: #fase1 id request.method == 'GET'
        formaDomicilio = DomicilioForm()
        return render(request,'domicilios/nuevoDomicilio.html',{'formaDomicilio':formaDomicilio})

def editarDomicilio(request,id):
    if request.method == 'POST': #fase 2, el form esta editado,y tiene que ser validado
        domicilio = Domicilio.objects.get(pk=id)
        formaDomicilio = DomicilioForm(request.POST,instance=domicilio) #() llenalo con la info de la persona
        if formaDomicilio.is_valid():
            formaDomicilio.save()
            return redirect('inicioDomicilio')
        else:
            return render(request,'domicilios/editarDomicilio.html',{'formaDomicilio':formaDomicilio})

    else:
        domicilio = Domicilio.objects.get(pk=id)
        formaDomicilio = DomicilioForm(instance=domicilio)
        return render(request,'domicilios/editarDomicilio.html',{'formaDomicilio':formaDomicilio})

def eliminarDomicilio(request,id):
    domicilio = Domicilio.objects.get(pk=id)
    domicilio.delete()
    return redirect('inicioDomicilio')