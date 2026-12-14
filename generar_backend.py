import os
from pathlib import Path

archivos = {
    "requirements.txt": """Django==6.1.4
djangorestframework==3.18.3
djangorestframework-simplejwt==5.5.1
drf-spectacular==0.30.0
drf-spectacular-sidecar==2026.10.1
django-cors-headers==4.9.0
python-dotenv==1.2.4
dj-database-url==3.1.2
psycopg[binary]==3.3.9
Pillow==13.0.0
""",
    ".gitignore": """.venv/
.env
__pycache__/
*.pyc
media/
db.sqlite3
""",
    ".env.example": """DJANGO_SECRET_KEY=cambia-esta-clave-secreta
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1
CORS_ALLOWED_ORIGINS=http://localhost:8081
DATABASE_URL=postgresql://postgres.PROJECT_REF:PASSWORD@aws-0-us-east-2.pooler.supabase.com:5432/postgres
THROTTLE_LOGIN=60/min
THROTTLE_REGISTRO=60/min
""",
    ".env": """DJANGO_SECRET_KEY=clave-secreta-yavirac-2026-videojuegos-genesis
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1
CORS_ALLOWED_ORIGINS=http://localhost:8081
DATABASE_URL=postgresql://postgres.ckhoccnvqxcmbstmftvj:danielatamayo06%40@aws-0-us-east-2.pooler.supabase.com:5432/postgres
THROTTLE_LOGIN=60/min
THROTTLE_REGISTRO=60/min
""",
    "manage.py": """#!/usr/bin/env python
import os
import sys

def main():
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
    from django.core.management import execute_from_command_line
    execute_from_command_line(sys.argv)

if __name__ == "__main__":
    main()
""",
    "config/__init__.py": "",
    "config/wsgi.py": """import os
from django.core.wsgi import get_wsgi_application
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
application = get_wsgi_application()
""",
    "config/settings.py": """import os
import socket
import sys
from datetime import timedelta
from pathlib import Path
import dj_database_url
from django.core.exceptions import ImproperlyConfigured
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

def leer_lista(nombre):
    return [v.strip() for v in os.getenv(nombre, "").split(",") if v.strip()]

def ip_red_local():
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as conexion:
        try:
            conexion.connect(("192.0.2.1", 80))
            return conexion.getsockname()[0]
        except OSError:
            return "127.0.0.1"

SECRET_KEY = os.environ["DJANGO_SECRET_KEY"]
DEBUG = os.getenv("DJANGO_DEBUG", "False") == "True"
ALLOWED_HOSTS = leer_lista("DJANGO_ALLOWED_HOSTS")
if DEBUG:
    ALLOWED_HOSTS += [ip_red_local(), "10.0.2.2"]

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "rest_framework",
    "rest_framework_simplejwt",
    "drf_spectacular",
    "drf_spectacular_sidecar",
    "corsheaders",
    "apps.nucleo",
    "apps.cuentas",
    "apps.videojuegos",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "corsheaders.middleware.CorsMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "config.urls"
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]
WSGI_APPLICATION = "config.wsgi.application"

EJECUTANDO_PRUEBAS = len(sys.argv) > 1 and sys.argv[1] == "test"
if EJECUTANDO_PRUEBAS:
    DATABASES = {"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": ":memory:"}}
    PASSWORD_HASHERS = ["django.contrib.auth.hashers.MD5PasswordHasher"]
else:
    URL_BASE_DATOS = os.getenv("DATABASE_URL", "")
    if not URL_BASE_DATOS:
        raise ImproperlyConfigured("Falta configurar DATABASE_URL en el archivo .env")
    DATABASES = {
        "default": dj_database_url.parse(URL_BASE_DATOS, ssl_require=True, conn_health_checks=True)
    }

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator", "OPTIONS": {"min_length": 8}},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

LANGUAGE_CODE = "es-ec"
TIME_ZONE = "America/Guayaquil"
USE_I18N = True
USE_TZ = True

STATIC_URL = "static/"
MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"
FOTO_MAX_BYTES = 2 * 1024 * 1024
CORS_ALLOWED_ORIGINS = leer_lista("CORS_ALLOWED_ORIGINS")

REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": ["rest_framework_simplejwt.authentication.JWTAuthentication"],
    "DEFAULT_PERMISSION_CLASSES": ["rest_framework.permissions.IsAuthenticated"],
    "DEFAULT_PAGINATION_CLASS": "rest_framework.pagination.PageNumberPagination",
    "PAGE_SIZE": 20,
    "DEFAULT_THROTTLE_RATES": {
        "login": os.getenv("THROTTLE_LOGIN", "5/min"),
        "registro": os.getenv("THROTTLE_REGISTRO", "10/min"),
    },
    "DEFAULT_SCHEMA_CLASS": "drf_spectacular.openapi.AutoSchema",
    "EXCEPTION_HANDLER": "apps.nucleo.manejador_errores.manejar_errores",
}

SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(minutes=15),
    "REFRESH_TOKEN_LIFETIME": timedelta(days=7),
    "ROTATE_REFRESH_TOKENS": True,
}

SPECTACULAR_SETTINGS = {
    "TITLE": "API Catálogo de Videojuegos",
    "DESCRIPTION": "Backend por capas: cuentas con JWT y CRUD de videojuegos por usuario.",
    "VERSION": "1.0.0",
    "SERVE_INCLUDE_SCHEMA": False,
    "SWAGGER_UI_DIST": "SIDECAR",
    "SWAGGER_UI_FAVICON_HREF": "SIDECAR",
    "REDOC_DIST": "SIDECAR",
    "COMPONENT_SPLIT_REQUEST": True,
}
""",
    "config/urls.py": """from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from django.views.generic import RedirectView
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/auth/", include("apps.cuentas.urls")),
    path("api/videojuegos/", include("apps.videojuegos.urls")),
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="docs"),
    path("", RedirectView.as_view(url="/api/docs/")),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
""",
    "apps/__init__.py": "",
    "apps/nucleo/__init__.py": "",
    "apps/nucleo/models.py": "",
    "apps/nucleo/apps.py": """from django.apps import AppConfig
from django.db.models.signals import post_migrate

class NucleoConfig(AppConfig):
    name = "apps.nucleo"
    verbose_name = "Núcleo compartido"

    def ready(self):
        from apps.nucleo.seguridad_rls import activar_rls_en_todas_las_tablas
        post_migrate.connect(activar_rls_en_todas_las_tablas, sender=self, dispatch_uid="nucleo_activar_rls")
""",
    "apps/nucleo/excepciones.py": """class ErrorAplicacion(Exception):
    mensaje = "Ocurrió un error."
    def __init__(self, mensaje=None):
        super().__init__(mensaje or self.mensaje)

class ErrorValidacion(ErrorAplicacion):
    def __init__(self, campos):
        super().__init__("Datos no válidos.")
        self.campos = campos

class NoEncontrado(ErrorAplicacion):
    mensaje = "El recurso solicitado no existe."

class Conflicto(ErrorAplicacion):
    mensaje = "La operación entra en conflicto con un dato existente."

class ErrorPersistencia(ErrorAplicacion):
    mensaje = "No fue posible acceder a la base de datos."
""",
    "apps/nucleo/persistencia.py": """from contextlib import contextmanager
from django.db import Error as ErrorBaseDatos
from apps.nucleo.excepciones import ErrorPersistencia

@contextmanager
def traducir_errores():
    try:
        yield
    except (ErrorBaseDatos, OSError) as error:
        raise ErrorPersistencia() from error
""",
    "apps/nucleo/manejador_errores.py": """from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import exception_handler as manejador_por_defecto
from apps.nucleo.excepciones import Conflicto, ErrorPersistencia, ErrorValidacion, NoEncontrado

CODIGOS_HTTP = [
    (NoEncontrado, status.HTTP_404_NOT_FOUND),
    (Conflicto, status.HTTP_409_CONFLICT),
    (ErrorPersistencia, status.HTTP_503_SERVICE_UNAVAILABLE),
]

def manejar_errores(error, contexto):
    respuesta = manejador_por_defecto(error, contexto)
    if respuesta is not None:
        return respuesta
    if isinstance(error, ErrorValidacion):
        return Response(error.campos, status=status.HTTP_400_BAD_REQUEST)
    for tipo_error, codigo in CODIGOS_HTTP:
        if isinstance(error, tipo_error):
            return Response({"detail": str(error)}, status=codigo)
    return None
""",
    "apps/nucleo/seguridad_rls.py": """from django.db import connections

def activar_rls_en_todas_las_tablas(sender, using="default", **kwargs):
    conexion = connections[using]
    if conexion.vendor != "postgresql":
        return
    with conexion.cursor() as cursor:
        for tabla in conexion.introspection.table_names(cursor):
            cursor.execute(f"ALTER TABLE {conexion.ops.quote_name(tabla)} ENABLE ROW LEVEL SECURITY")
""",
    "apps/cuentas/__init__.py": "",
    "apps/cuentas/apps.py": """from django.apps import AppConfig
class CuentasConfig(AppConfig):
    name = "apps.cuentas"
""",
    "apps/cuentas/interfaces/__init__.py": "",
    "apps/cuentas/interfaces/repositorio_usuarios.py": """from abc import ABC, abstractmethod

class RepositorioUsuarios(ABC):
    @abstractmethod
    def existe_username(self, username: str) -> bool: ...
    @abstractmethod
    def existe_email(self, email: str) -> bool: ...
    @abstractmethod
    def crear(self, username: str, email: str, password: str): ...
""",
    "apps/cuentas/repositories/__init__.py": "",
    "apps/cuentas/repositories/repositorio_django.py": """from django.contrib.auth import get_user_model
from apps.cuentas.interfaces.repositorio_usuarios import RepositorioUsuarios
from apps.nucleo.persistencia import traducir_errores

User = get_user_model()

class RepositorioUsuariosDjango(RepositorioUsuarios):
    def existe_username(self, username: str) -> bool:
        with traducir_errores():
            return User.objects.filter(username__iexact=username).exists()

    def existe_email(self, email: str) -> bool:
        with traducir_errores():
            return User.objects.filter(email__iexact=email).exists()

    def crear(self, username: str, email: str, password: str):
        with traducir_errores():
            return User.objects.create_user(username=username, email=email, password=password)
""",
    "apps/cuentas/services/__init__.py": "",
    "apps/cuentas/services/servicio_cuentas.py": """from types import SimpleNamespace
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from apps.cuentas.interfaces.repositorio_usuarios import RepositorioUsuarios
from apps.nucleo.excepciones import ErrorValidacion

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
        usuario_tmp = SimpleNamespace(username=username, email=email, first_name="", last_name="")
        try:
            self._validar_contrasena(password, usuario_tmp)
        except ValidationError as error:
            errores["password"] = list(error.messages)
        if errores:
            raise ErrorValidacion(errores)
        return self._repositorio.crear(username, email, password)
""",
    "apps/cuentas/serializers/__init__.py": "",
    "apps/cuentas/serializers/cuentas_serializer.py": """from django.contrib.auth import get_user_model
from django.contrib.auth.validators import UnicodeUsernameValidator
from rest_framework import serializers

class RegistroSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=150, validators=[UnicodeUsernameValidator()])
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True, trim_whitespace=False, max_length=128)

class UsuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = get_user_model()
        fields = ["id", "username", "email"]
        read_only_fields = fields
""",
    "apps/cuentas/contenedor.py": """from apps.cuentas.repositories.repositorio_django import RepositorioUsuariosDjango
from apps.cuentas.services.servicio_cuentas import ServicioCuentas

def construir_servicio_cuentas():
    return ServicioCuentas(RepositorioUsuariosDjango())
""",
    "apps/cuentas/controllers/__init__.py": "",
    "apps/cuentas/controllers/cuentas_controller.py": """from drf_spectacular.utils import extend_schema
from rest_framework import status
from rest_framework.generics import GenericAPIView
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.throttling import ScopedRateThrottle
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from apps.cuentas.contenedor import construir_servicio_cuentas
from apps.cuentas.serializers.cuentas_serializer import RegistroSerializer, UsuarioSerializer

class ControladorRegistro(GenericAPIView):
    serializer_class = RegistroSerializer
    permission_classes = [AllowAny]
    authentication_classes = []
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "registro"
    fabrica_servicio = staticmethod(construir_servicio_cuentas)

    @extend_schema(responses={201: UsuarioSerializer}, tags=["Cuentas"])
    def post(self, request):
        serializador = self.get_serializer(data=request.data)
        serializador.is_valid(raise_exception=True)
        usuario = self.fabrica_servicio().registrar(**serializador.validated_data)
        return Response(UsuarioSerializer(usuario).data, status=status.HTTP_201_CREATED)

@extend_schema(tags=["Cuentas"])
class ControladorLogin(TokenObtainPairView):
    permission_classes = [AllowAny]
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "login"

@extend_schema(tags=["Cuentas"])
class ControladorRefrescar(TokenRefreshView):
    permission_classes = [AllowAny]
""",
    "apps/cuentas/urls.py": """from django.urls import path
from apps.cuentas.controllers.cuentas_controller import ControladorLogin, ControladorRefrescar, ControladorRegistro

urlpatterns = [
    path("registro/", ControladorRegistro.as_view(), name="registro"),
    path("token/", ControladorLogin.as_view(), name="login"),
    path("token/refrescar/", ControladorRefrescar.as_view(), name="token-refrescar"),
]
""",
    "apps/videojuegos/__init__.py": "",
    "apps/videojuegos/apps.py": """from django.apps import AppConfig
class VideojuegosConfig(AppConfig):
    name = "apps.videojuegos"
""",
    "apps/videojuegos/models/__init__.py": "from .videojuego import Videojuego\n",
    "apps/videojuegos/models/videojuego.py": """import os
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
""",
    "apps/videojuegos/excepciones.py": """from apps.nucleo.excepciones import Conflicto, NoEncontrado

class VideojuegoNoEncontrado(NoEncontrado):
    mensaje = "El videojuego solicitado no existe."

class TituloDuplicado(Conflicto):
    mensaje = "Ya existe un videojuego con ese título."
""",
    "apps/videojuegos/interfaces/__init__.py": "",
    "apps/videojuegos/interfaces/repositorio_videojuegos.py": """from abc import ABC, abstractmethod

class LectorVideojuegos(ABC):
    @abstractmethod
    def listar(self, propietario, texto=None, genero=None): ...
    @abstractmethod
    def obtener_por_id(self, propietario, juego_id): ...
    @abstractmethod
    def existe_titulo(self, propietario, titulo, excluir_id=None): ...

class EscritorVideojuegos(ABC):
    @abstractmethod
    def crear(self, propietario, datos): ...
    @abstractmethod
    def actualizar(self, juego, datos): ...
    @abstractmethod
    def eliminar(self, juego): ...
    @abstractmethod
    def guardar_foto(self, juego, archivo): ...

class RepositorioVideojuegos(LectorVideojuegos, EscritorVideojuegos, ABC):
    pass
""",
    "apps/videojuegos/repositories/__init__.py": "",
    "apps/videojuegos/repositories/repositorio_django.py": """from django.db.models import Q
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
""",
    "apps/videojuegos/services/__init__.py": "",
    "apps/videojuegos/services/servicio_videojuegos.py": """from apps.videojuegos.excepciones import TituloDuplicado, VideojuegoNoEncontrado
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
""",
    "apps/videojuegos/serializers/__init__.py": "",
    "apps/videojuegos/serializers/videojuego_serializer.py": """from django.conf import settings
from rest_framework import serializers
from apps.videojuegos.models import Videojuego

TIPOS_FOTO_PERMITIDOS = ("image/jpeg", "image/png")

class CoordenadaSerializer(serializers.Serializer):
    latitud = serializers.FloatField(min_value=-90, max_value=90)
    longitud = serializers.FloatField(min_value=-180, max_value=180)

class VideojuegoSerializer(serializers.ModelSerializer):
    coordenada = CoordenadaSerializer(source="*")
    foto = serializers.ImageField(read_only=True)

    class Meta:
        model = Videojuego
        fields = ["id", "titulo", "descripcion", "genero", "plataforma", "coordenada", "foto"]
        read_only_fields = ["id"]

class FotoSerializer(serializers.Serializer):
    foto = serializers.ImageField()

    def validate_foto(self, archivo):
        if archivo.size > settings.FOTO_MAX_BYTES:
            limite_mb = settings.FOTO_MAX_BYTES // (1024 * 1024)
            raise serializers.ValidationError(f"La foto no puede superar {limite_mb} MB.")
        if getattr(archivo, "content_type", None) not in TIPOS_FOTO_PERMITIDOS:
            raise serializers.ValidationError("Solo se aceptan fotos JPG o PNG.")
        return archivo
""",
    "apps/videojuegos/permisos.py": """from rest_framework.permissions import BasePermission

class EsPropietario(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.propietario_id == request.user.id
""",
    "apps/videojuegos/contenedor.py": """from apps.videojuegos.repositories.repositorio_django import RepositorioVideojuegosDjango
from apps.videojuegos.services.servicio_videojuegos import ServicioVideojuegos

def construir_servicio_videojuegos():
    return ServicioVideojuegos(RepositorioVideojuegosDjango())
""",
    "apps/videojuegos/controllers/__init__.py": "",
    "apps/videojuegos/controllers/videojuego_controller.py": """from drf_spectacular.types import OpenApiTypes
from drf_spectacular.utils import OpenApiParameter, extend_schema
from rest_framework import status
from rest_framework.generics import GenericAPIView
from rest_framework.parsers import FormParser, MultiPartParser
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from apps.videojuegos.contenedor import construir_servicio_videojuegos
from apps.videojuegos.permisos import EsPropietario
from apps.videojuegos.serializers.videojuego_serializer import FotoSerializer, VideojuegoSerializer

class ControladorBaseVideojuegos(GenericAPIView):
    permission_classes = [IsAuthenticated, EsPropietario]
    serializer_class = VideojuegoSerializer
    fabrica_servicio = staticmethod(construir_servicio_videojuegos)

    @property
    def servicio(self):
        return self.fabrica_servicio()

    def validar(self, parcial=False):
        serializador = self.get_serializer(data=self.request.data, partial=parcial)
        serializador.is_valid(raise_exception=True)
        return serializador.validated_data

    def obtener_juego(self, juego_id):
        juego = self.servicio.obtener(self.request.user, juego_id)
        self.check_object_permissions(self.request, juego)
        return juego

class ControladorColeccionVideojuegos(ControladorBaseVideojuegos):
    @extend_schema(
        parameters=[
            OpenApiParameter("search", OpenApiTypes.STR, description="Busca en título, descripción y plataforma."),
            OpenApiParameter("genero", OpenApiTypes.STR, description="accion, aventura, rpg, deportes o estrategia."),
            OpenApiParameter("page", OpenApiTypes.INT, description="Número de página (20 por página)."),
        ],
        operation_id="videojuegos_listar",
        tags=["Videojuegos"],
    )
    def get(self, request):
        juegos = self.servicio.listar(
            request.user,
            texto=request.query_params.get("search"),
            genero=request.query_params.get("genero"),
        )
        pagina = self.paginate_queryset(juegos)
        datos = self.get_serializer(pagina, many=True).data
        return self.get_paginated_response(datos)

    @extend_schema(tags=["Videojuegos"])
    def post(self, request):
        juego = self.servicio.crear(request.user, self.validar())
        return Response(self.get_serializer(juego).data, status=status.HTTP_201_CREATED)

@extend_schema(tags=["Videojuegos"])
class ControladorVideojuego(ControladorBaseVideojuegos):
    def get(self, request, juego_id):
        return Response(self.get_serializer(self.obtener_juego(juego_id)).data)

    def put(self, request, juego_id):
        return self.actualizar(juego_id, parcial=False)

    def patch(self, request, juego_id):
        return self.actualizar(juego_id, parcial=True)

    def delete(self, request, juego_id):
        self.obtener_juego(juego_id)
        self.servicio.eliminar(request.user, juego_id)
        return Response(status=status.HTTP_204_NO_CONTENT)

    def actualizar(self, juego_id, parcial):
        self.obtener_juego(juego_id)
        juego = self.servicio.actualizar(self.request.user, juego_id, self.validar(parcial))
        return Response(self.get_serializer(juego).data)

@extend_schema(request={"multipart/form-data": FotoSerializer}, responses=VideojuegoSerializer, tags=["Videojuegos"])
class ControladorFotoVideojuego(ControladorBaseVideojuegos):
    serializer_class = FotoSerializer
    parser_classes = [MultiPartParser, FormParser]

    def post(self, request, juego_id):
        self.obtener_juego(juego_id)
        archivo = self.validar()["foto"]
        juego = self.servicio.subir_foto(request.user, juego_id, archivo)
        return Response(VideojuegoSerializer(juego, context=self.get_serializer_context()).data)
""",
    "apps/videojuegos/urls.py": """from django.urls import path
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
""",
    "apps/videojuegos/tests.py": """from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.test import APITestCase

User = get_user_model()

class ApiVideojuegosTests(APITestCase):
    def setUp(self):
        self.u1 = User.objects.create_user(username="genesis", email="g@test.com", password="Clave-Segura-9")
        self.u2 = User.objects.create_user(username="otro", email="o@test.com", password="Clave-Segura-9")
        res = self.client.post("/api/auth/token/", {"username": "genesis", "password": "Clave-Segura-9"}, format="json")
        self.token1 = res.data["access"]
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {self.token1}")

    def test_crud_y_aislamiento_entre_usuarios(self):
        payload = {
            "titulo": "Free Fire",
            "descripcion": "Battle Royale móvil",
            "genero": "accion",
            "plataforma": "Android, iOS",
            "coordenada": {"latitud": -0.22, "longitud": -78.51},
        }
        r_post = self.client.post("/api/videojuegos/", payload, format="json")
        self.assertEqual(r_post.status_code, status.HTTP_201_CREATED)
        juego_id = r_post.data["id"]

        # Nombre duplicado -> 409
        r_dup = self.client.post("/api/videojuegos/", payload, format="json")
        self.assertEqual(r_dup.status_code, status.HTTP_409_CONFLICT)

        # Otro usuario -> 404
        res2 = self.client.post("/api/auth/token/", {"username": "otro", "password": "Clave-Segura-9"}, format="json")
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {res2.data['access']}")
        r_ajeno = self.client.get(f"/api/videojuegos/{juego_id}/")
        self.assertEqual(r_ajeno.status_code, status.HTTP_404_NOT_FOUND)
""",
}

for ruta, contenido in archivos.items():
    p = Path(ruta)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(contenido, encoding="utf-8")

print("Backend Django generado con éxito.")
