from apps.nucleo.excepciones import Conflicto, NoEncontrado

class VideojuegoNoEncontrado(NoEncontrado):
    mensaje = "El videojuego solicitado no existe."

class TituloDuplicado(Conflicto):
    mensaje = "Ya existe un videojuego con ese título."
