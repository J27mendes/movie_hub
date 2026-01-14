from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth.models import User
from movies.models import WatchlistItem
from unittest.mock import patch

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

    @patch('movies.services.TMDBService.get_movie_details')
    def test_add_to_watchlist_authenticated(self, mock_tmdb):
        """Valida que um usuário logado pode adicionar um filme com mock do TMDB"""
        
        mock_tmdb.return_value = {
            "title": "The Matrix",
            "release_date": "1999-03-31",
            "poster_path": "/path/to/poster.jpg"
        }
        
        self.client.force_authenticate(user=self.user)
        # ID do filme Matrix
        data = {"tmdb_id": 603, "status": "planned"}
        response = self.client.post(self.watchlist_url, data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(WatchlistItem.objects.filter(user=self.user).count(), 1)

    def test_add_to_watchlist_unauthenticated(self):
        """Garante que usuários não logados são bloqueados (Segurança)"""
        data = {"tmdb_id": 603, "status": "planned"}
        self.client.force_authenticate(user=None)
        response = self.client.post(self.watchlist_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)