from django.contrib.auth import get_user_model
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
