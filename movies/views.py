from rest_framework import viewsets, views, status, permissions, generics
from rest_framework.response import Response
from django.contrib.auth.models import User
from .models import WatchlistItem
from .serializers import WatchlistItemSerializer, RegisterSerializer
from drf_spectacular.utils import extend_schema, OpenApiParameter 
from drf_spectacular.types import OpenApiTypes 
from .services import TMDBService

@extend_schema(auth=[], responses={201: RegisterSerializer})
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    permission_classes = [permissions.AllowAny] 
    serializer_class = RegisterSerializer

class TMDBSearchView(views.APIView):
    permission_classes = [permissions.IsAuthenticated]

    @extend_schema(
        summary="Busca filmes no TMDB",
        description="Realiza uma busca textual por títulos de filmes integrando com a API externa.",
        parameters=[
            OpenApiParameter(
                name='query',
                description='Texto de busca (ex: Matrix)',
                required=True,
                type=OpenApiTypes.STR,
                location=OpenApiParameter.QUERY,
            ),
            OpenApiParameter(
                name='page',
                description='Número da página dos resultados',
                required=False,
                type=OpenApiTypes.INT,
                location=OpenApiParameter.QUERY,
            ),
        ],
        responses={200: OpenApiTypes.OBJECT}
    )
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
        
        status_param = self.request.query_params.get('status')
        if status_param:
            queryset = queryset.filter(status=status_param)
            
        watched_param = self.request.query_params.get('watched')
        if watched_param is not None:
            if watched_param.lower() == 'true':
                queryset = queryset.filter(status='watched')
            else:
                queryset = queryset.exclude(status='watched')
                
        return queryset

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)