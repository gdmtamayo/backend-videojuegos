from drf_spectacular.types import OpenApiTypes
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
