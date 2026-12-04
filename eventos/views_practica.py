from django.http import Http404, HttpResponse, JsonResponse
from django.shortcuts import redirect
 
 
def indice(request):
    return HttpResponse("Laboratorio de rutas: prueba /practica/hola/Ana/")


# ejercicio: crear una vista que compruebe que un numero es par o impar
def par_impar(request, numero):
    if numero % 2 == 0:
        return HttpResponse(f"{numero} es par.")
    else:
        return HttpResponse(f"{numero} es impar.")