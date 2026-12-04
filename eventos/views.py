from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from django.utils import timezone
from .models import Evento, Categoria

# primera vista de la app eventos
# def inicio(request):
   # return HttpResponse("Hola mundo, estoy aprendiendo Django")

def inicio(request):

    proximos = (
        Evento.objects.filter(publicado=True, fecha_inicio__gte=timezone.now())
        .select_related("categoria")[:6]
    )

    contexto = {
        "proximos": proximos,   
        "titulo": "Jueves 26 de noviembre",
        "subtitulo": "Lo que pasa en tu ciudad, en un solo lugar.",
        "eventos": proximos,
        "nombre": "Jose Luis Calle Condori",
    }
    return render(request, "eventos/inicio.html", contexto)


def detalle(request, pk):
    evento = get_object_or_404(
        Evento.objects.select_related("categoria"), pk=pk, publicado=True
    )
    return render(request, "eventos/detalle.html", {"evento": evento})


def categoria(request, pk):
    categoria = get_object_or_404(Categoria, pk=pk)
    eventos = categoria.eventos.filter(
        publicado=True, fecha_inicio__gte=timezone.now()
    ).select_related("categoria")
    contexto = {
        "titulo": categoria.nombre,
        "subtitulo": f"Próximos eventos de la categoría {categoria.nombre}.",
        "eventos": eventos,
    }
    return render(request, "eventos/inicio.html", contexto)


def blog(request):
    datos = {
       
        "id": 1,
        "nombre_prod": "Teclado",
        "precio": 200,
    }
    return render(request, "eventos/blog.html", datos)



def acerca(request):
    return render(request, "eventos/acerca.html")