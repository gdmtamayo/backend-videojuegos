from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from apps.cuentas.interfaces.repositorio_usuarios import RepositorioUsuarios
from apps.nucleo.excepciones import ErrorValidacion

User = get_user_model()


class ServicioCuentas:
    def __init__(self, repositorio: RepositorioUsuarios, validar_contrasena=validate_password):
        self._repositorio = repositorio
        self._validar_contrasena = validar_contrasena

    def registrar(self, username, email, password):
        errores = {}
        if self._repositorio.existe_username(username):
            errores["username"] = ["Ya existe un usuario con ese nombre."]
        if self._repositorio.existe_email(email):
            errores["email"] = ["Ya existe un usuario con ese correo."]
        usuario_tmp = User(username=username, email=email, first_name="", last_name="")
        try:
            self._validar_contrasena(password, usuario_tmp)
        except ValidationError as error:
            errores["password"] = list(error.messages)
        if errores:
            raise ErrorValidacion(errores)
        return self._repositorio.crear(username, email, password)