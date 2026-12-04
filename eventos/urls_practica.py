from django.urls import path
 
from . import views_practica as v
 
app_name = "practica"
 
urlpatterns = [
    path("", v.indice, name="indice"),

    
]