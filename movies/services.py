import requests
from django.conf import settings
from rest_framework.exceptions import APIException

class TMDBService:
    BASE_URL = "https://api.themoviedb.org/3"
    
    @classmethod
    def get_headers(cls):
        return {
            "Authorization": f"Bearer {settings.TMDB_API_KEY}",
            "Content-Type": "application/json;charset=utf-8"
        }

    @classmethod
    def _call_api(cls, endpoint, params=None):
        try:
            response = requests.get(
                f"{cls.BASE_URL}/{endpoint}", 
                headers=cls.get_headers(), 
                params=params,
                timeout=10
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 401:
                raise APIException("TMDB API Key inválida.")
            raise APIException(f"Erro no TMDB: {str(e)}")
        except requests.exceptions.RequestException:
            raise APIException("Falha na comunicação com TMDB.")

    @classmethod
    def search_movies(cls, query, page=1):
        return cls._call_api("search/movie", {"query": query, "page": page, "language": "pt-BR"})

    @classmethod
    def get_movie_details(cls, tmdb_id):
        return cls._call_api(f"movie/{tmdb_id}", {"language": "pt-BR"})