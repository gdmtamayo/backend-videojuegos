import os
import uuid
from django.conf import settings
from django.db import models

def ruta_foto(instancia, nombre_archivo):
    extension = os.path.splitext(nombre_archivo)[1].lower() or ".jpg"
    return f"videojuegos/{instancia.id}-{uuid.uuid4().hex[:8]}{extension}"

class Videojuego(models.Model):
    class Genero(models.TextChoices):
        ACCION = "accion", "Acción"
        AVENTURA = "aventura", "Aventura"
        RPG = "rpg", "RPG"
        DEPORTES = "deportes", "Deportes"
        ESTRATEGIA = "estrategia", "Estrategia"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    propietario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="videojuegos")
    titulo = models.CharField(max_length=120)
    descripcion = models.TextField()
    genero = models.CharField(max_length=20, choices=Genero.choices)
    plataforma = models.CharField(max_length=80)
    latitud = models.FloatField()
    longitud = models.FloatField()
    foto = models.ImageField(upload_to=ruta_foto, null=True, blank=True)
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["titulo"]

    def __str__(self):
        return self.titulo
