from django.urls import path
from . import views
urlpatterns = [ 
    path("home/",views.saludo, name = "vistaPrincipal"),
    path("pestaña1/",views.futbol, name = "vistaFutbol"),
    path("pestaña2/",views.basquet,name = "vistaBasquet"),
    path("pestaña3/",views.objeto),
    path("principal/",views.primeraVista, name = "vistaSecundaria"),
]