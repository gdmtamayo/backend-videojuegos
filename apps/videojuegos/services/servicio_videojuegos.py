from apps.videojuegos.excepciones import TituloDuplicado, VideojuegoNoEncontrado
from apps.videojuegos.interfaces.repositorio_videojuegos import RepositorioVideojuegos

class ServicioVideojuegos:
    def __init__(self, repositorio: RepositorioVideojuegos):
        self._repositorio = repositorio

    def listar(self, usuario, texto=None, genero=None):
        texto = texto.strip() if texto else None
        return self._repositorio.listar(usuario, texto, genero)

    def obtener(self, usuario, juego_id):
        juego = self._repositorio.obtener_por_id(usuario, juego_id)
        if juego is None:
            raise VideojuegoNoEncontrado()
        return juego

    def crear(self, usuario, datos):
        self._validar_titulo_disponible(usuario, datos["titulo"])
        return self._repositorio.crear(usuario, datos)

    def actualizar(self, usuario, juego_id, datos):
        juego = self.obtener(usuario, juego_id)
        if "titulo" in datos:
            self._validar_titulo_disponible(usuario, datos["titulo"], excluir_id=juego.id)
        return self._repositorio.actualizar(juego, datos)

    def eliminar(self, usuario, juego_id):
        self._repositorio.eliminar(self.obtener(usuario, juego_id))

    def subir_foto(self, usuario, juego_id, archivo):
        juego = self.obtener(usuario, juego_id)
        return self._repositorio.guardar_foto(juego, archivo)

    def _validar_titulo_disponible(self, usuario, titulo, excluir_id=None):
        if self._repositorio.existe_titulo(usuario, titulo, excluir_id):
            raise TituloDuplicado()
