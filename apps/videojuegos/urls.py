from django.urls import path
from apps.videojuegos.controllers.videojuego_controller import (
    ControladorColeccionVideojuegos,
    ControladorFotoVideojuego,
    ControladorVideojuego,
)

urlpatterns = [
    path("", ControladorColeccionVideojuegos.as_view(), name="videojuegos-coleccion"),
    path("<uuid:juego_id>/", ControladorVideojuego.as_view(), name="videojuegos-detalle"),
    path("<uuid:juego_id>/foto/", ControladorFotoVideojuego.as_view(), name="videojuegos-foto"),
]
