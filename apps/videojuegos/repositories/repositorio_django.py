from django.db.models import Q
from apps.nucleo.persistencia import traducir_errores
from apps.videojuegos.interfaces.repositorio_videojuegos import RepositorioVideojuegos
from apps.videojuegos.models import Videojuego

class RepositorioVideojuegosDjango(RepositorioVideojuegos):
    def listar(self, propietario, texto=None, genero=None):
        with traducir_errores():
            consulta = Videojuego.objects.filter(propietario=propietario)
            if texto:
                consulta = consulta.filter(
                    Q(titulo__icontains=texto) | Q(descripcion__icontains=texto) | Q(plataforma__icontains=texto)
                )
            if genero:
                consulta = consulta.filter(genero=genero)
            return list(consulta)

    def obtener_por_id(self, propietario, juego_id):
        with traducir_errores():
            return Videojuego.objects.filter(propietario=propietario, id=juego_id).first()

    def existe_titulo(self, propietario, titulo, excluir_id=None):
        with traducir_errores():
            consulta = Videojuego.objects.filter(propietario=propietario, titulo__iexact=titulo)
            if excluir_id:
                consulta = consulta.exclude(id=excluir_id)
            return consulta.exists()

    def crear(self, propietario, datos):
        with traducir_errores():
            return Videojuego.objects.create(propietario=propietario, **datos)

    def actualizar(self, juego, datos):
        with traducir_errores():
            for campo, valor in datos.items():
                setattr(juego, campo, valor)
            juego.save()
            return juego

    def eliminar(self, juego):
        with traducir_errores():
            if juego.foto:
                juego.foto.delete(save=False)
            juego.delete()

    def guardar_foto(self, juego, archivo):
        with traducir_errores():
            if juego.foto:
                juego.foto.delete(save=False)
            juego.foto.save(archivo.name, archivo, save=True)
            return juego
