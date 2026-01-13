from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import WatchlistViewSet, TMDBSearchView, TMDBMovieDetailView

router = DefaultRouter()
router.register(r'watchlist', WatchlistViewSet, basename='watchlist')

urlpatterns = [
    # Endpoints do TMDB
    path('tmdb/search/', TMDBSearchView.as_view(), name='tmdb-search'),
    path('tmdb/movies/<int:tmdb_id>/', TMDBMovieDetailView.as_view(), name='tmdb-detail'),
    
    # Endpoints da Watchlist (CRUD automático via Router)
    path('', include(router.urls)),
]
