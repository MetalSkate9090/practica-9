from django.http import HttpResponse
from django.urls import path


def hola_docker(request):
    return HttpResponse("<h1>¡Hola desde Docker!</h1>")


urlpatterns = [
    path("", hola_docker, name="hola_docker"),
]
