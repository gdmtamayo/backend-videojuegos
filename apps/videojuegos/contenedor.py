from apps.videojuegos.repositories.repositorio_django import RepositorioVideojuegosDjango
from apps.videojuegos.services.servicio_videojuegos import ServicioVideojuegos

def construir_servicio_videojuegos():
    return ServicioVideojuegos(RepositorioVideojuegosDjango())
