from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth.models import User
from movies.models import WatchlistItem
from movies.serializers import WatchlistItemSerializer

class MovieHubTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='password123')
        # URLs
        self.register_url = reverse('auth_register')
        self.login_url = reverse('token_obtain_pair')
        self.watchlist_url = reverse('watchlist-list')

    def test_user_registration(self):
        """Valida o registro de um novo usuário"""
        data = {
            "username": "newuser",
            "password": "newpassword123",
            "email": "new@email.com"
        }
        response = self.client.post(self.register_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_add_to_watchlist_authenticated(self):
        """Valida que um usuário logado pode adicionar um filme"""
        self.client.force_authenticate(user=self.user)
        # ID do filme Matrix
        data = {"tmdb_id": 603, "status": "planned"}
        response = self.client.post(self.watchlist_url, data)
        
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(WatchlistItem.objects.filter(user=self.user).count(), 1)

    def test_add_to_watchlist_unauthenticated(self):
        """Garante que usuários não logados são bloqueados (Segurança)"""
        data = {"tmdb_id": 603, "status": "planned"}
        response = self.client.post(self.watchlist_url, data)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)