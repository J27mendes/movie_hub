from rest_framework import viewsets, views, status, permissions, generics
from rest_framework.response import Response
from django.contrib.auth.models import User
from .models import WatchlistItem
from .serializers import WatchlistItemSerializer, RegisterSerializer
from .services import TMDBService

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    permission_classes = [permissions.AllowAny] 
    serializer_class = RegisterSerializer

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
        # Filtra do usuário logado 
        queryset = WatchlistItem.objects.filter(user=self.request.user)
        
        # Filtro por status
        status_filter = self.request.query_params.get('status')
        if status_filter:
            queryset = queryset.filter(status=status_filter)
        return queryset

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)