"""
URL configuration for sap project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from personas.views import detallePersonas, nuevaPersona, editarPersona, eliminarPersona, nuevaDomicilio, \
    eliminarDomicilio, editarDomicilio, detalleDomicilio
from webapp.views import Bienvenido, BienvenidoDomicilio

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', Bienvenido, name='inicio'),
    path('detalle/<int:id>/', detallePersonas, name='Detalle'),
    path('Nuevo/', nuevaPersona, name='nuevaPersona'),
    path('editar/<int:id>/', editarPersona, name='editar'),
    path('eliminar/<int:id>/', eliminarPersona, name='eliminar'),
    #-------DOMICILIO-----
    path('domicilios/', BienvenidoDomicilio, name='inicioDomicilio'),
    path('detalleD/<int:id>/', detalleDomicilio, name='detalleD'),
    path('NuevoD/', nuevaDomicilio, name='nuevaDomicilio'),
    path('editarD/<int:id>/', editarDomicilio, name='editarD'),
    path('eliminarD/<int:id>/', eliminarDomicilio, name='eliminarD'),
]
