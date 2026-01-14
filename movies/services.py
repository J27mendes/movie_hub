import requests
import logging
from django.conf import settings
from rest_framework.exceptions import APIException
from django.core.cache import cache

logger = logging.getLogger(__name__)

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
            
            if response.status_code == 429:
                logger.warning("TMDB: Rate Limit atingido.")
                raise APIException("Muitas requisições ao TMDB. Tente novamente em instantes.", code=429)

            response.raise_for_status()
            return response.json()

        except requests.exceptions.HTTPError as e:
            status_code = e.response.status_code
            if status_code == 401:
                logger.error("TMDB: API Key inválida ou expirada.")
                raise APIException("Erro de autenticação com o provedor de filmes.")
            
            if status_code == 404:
                logger.info(f"TMDB: Recurso não encontrado no endpoint: {endpoint}")
                return None 

            logger.error(f"TMDB: Erro HTTP {status_code} no endpoint {endpoint}")
            raise APIException(f"O serviço de filmes retornou um erro inesperado.")

        except requests.exceptions.Timeout:
            logger.error(f"TMDB: Timeout ao acessar {endpoint}")
            raise APIException("O serviço de filmes demorou muito a responder. Tente novamente.")

        except requests.exceptions.RequestException as e:
            logger.error(f"TMDB: Falha de conexão: {str(e)}")
            raise APIException("Não foi possível conectar ao serviço de filmes (TMDB).")

    @classmethod
    def search_movies(cls, query, page=1):
        logger.info(f"TMDB: Buscando filme por texto: '{query}' - Página {page}")
        return cls._call_api("search/movie", {"query": query, "page": page, "language": "pt-BR"})

    @classmethod
    def get_movie_details(cls, tmdb_id):
        cache_key = f"movie_detail_{tmdb_id}"
        cached_data = cache.get(cache_key)
    
        if cached_data:
            logger.info(f"Cache hit para o filme {tmdb_id}")
            return cached_data

        logger.info(f"Cache miss para o filme {tmdb_id}. Chamando API externa.")
        data = cls._call_api(f"movie/{tmdb_id}", {"language": "pt-BR"})
        
        if data:
            cache.set(cache_key, data, 86400)
            
        return data