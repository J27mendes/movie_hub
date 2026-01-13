from rest_framework import serializers
from django.contrib.auth.models import User
from .models import WatchlistItem
from .services import TMDBService
class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    class Meta:
        model = User
        fields = ('username', 'email', 'password')

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email', ''),
            password=validated_data['password']
        )
        return user
class WatchlistItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = WatchlistItem
        fields = [
            'id', 'tmdb_id', 'title', 'release_date', 
            'poster_path', 'status', 'rating', 'notes', 
            'created_at', 'updated_at'
        ]
        read_only_fields = ['title', 'release_date', 'poster_path', 'created_at', 'updated_at']

    def create(self, validated_data):
        tmdb_id = validated_data.get('tmdb_id')
        tmdb_service = TMDBService()
        
        try:
            movie_details = tmdb_service.get_movie_details(tmdb_id)
            
            if not movie_details:
                raise serializers.ValidationError({"tmdb_id": "Filme não encontrado no TMDB."})
            
            # Cache local vindo do TMDB
            validated_data['title'] = movie_details.get('title')
            validated_data['release_date'] = movie_details.get('release_date')
            validated_data['poster_path'] = movie_details.get('poster_path')
            
        except Exception as e:
            raise serializers.ValidationError({
                "network_error": f"Falha ao conectar com o TMDB: {str(e)}"
            })

        return super().create(validated_data)