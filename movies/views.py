from rest_framework import viewsets, views, status, permissions
from rest_framework.response import Response
from .models import WatchlistItem
from .serializers import WatchlistItemSerializer, RegisterSerializer
from .services import TMDBService

class TMDBSearchView(views.APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        query = request.query_params.get('query')
        page = request.query_params.get('page', 1)
        if not query:
            return Response({"error": "Query parameter is required"}, status=400)
        
        data = TMDBService.search_movies(query, page)
        return Response(data)

class TMDBMovieDetailView(views.APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, tmdb_id):
        data = TMDBService.get_movie_details(tmdb_id)
        return Response(data)

class WatchlistItemViewSet(viewsets.ModelViewSet):
    serializer_class = WatchlistItemSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        queryset = WatchlistItem.objects.filter(user=self.request.user)
        status_filter = self.request.query_params.get('status')
        if status_filter:
            queryset = queryset.filter(status=status_filter)
        return queryset

    def perform_create(self, serializer):
        tmdb_id = self.request.data.get('tmdb_id')
        # Busca cache no TMDB antes de salvar
        movie_data = TMDBService.get_movie_details(tmdb_id)
        serializer.save(
            user=self.request.user,
            title=movie_data.get('title'),
            release_date=movie_data.get('release_date') or None,
            poster_path=movie_data.get('poster_path')
        )