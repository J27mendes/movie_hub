from rest_framework import serializers
from rest_framework.validators import UniqueTogetherValidator
from rest_framework.validators import UniqueValidator
from django.core.validators import RegexValidator
from django.contrib.auth.models import User
from .models import WatchlistItem
from .services import TMDBService

class RegisterSerializer(serializers.ModelSerializer):
    username = serializers.CharField(
        validators=[
            RegexValidator(
                regex=r'^[A-Za-zÀ-ÿ ]+$',
                message='O nome de usuário deve conter apenas letras e espaços.'
            ),
            UniqueValidator(
                queryset=User.objects.all(),
                message='Este nome de usuário já está sendo utilizado.'
            )
        ]
    )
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
    user = serializers.HiddenField(default=serializers.CurrentUserDefault())
    class Meta:
        model = WatchlistItem
        fields = [
            'id', 'user', 'tmdb_id', 'title', 'release_date', 
            'poster_path', 'status', 'rating', 'notes', 
            'created_at', 'updated_at'
        ]
        read_only_fields = ['title', 'release_date', 'poster_path', 'created_at', 'updated_at']

        # VALIDADOR DE UNICIDADE: Captura o erro antes de chegar ao Banco de Dados
        validators = [
            UniqueTogetherValidator(
                queryset=WatchlistItem.objects.all(),
                fields=['user', 'tmdb_id'], 
                message="Você já adicionou este filme à sua watchlist."
            )
        ]

    def create(self, validated_data):
        tmdb_id = validated_data.get('tmdb_id')
        
        try:
            movie_details = TMDBService.get_movie_details(tmdb_id)
            
            if not movie_details:
                raise serializers.ValidationError({"tmdb_id": "Filme não encontrado no TMDB."})
            
            validated_data['title'] = movie_details.get('title')
            validated_data['release_date'] = movie_details.get('release_date') or None
            validated_data['poster_path'] = movie_details.get('poster_path')
            
        except serializers.ValidationError:
            raise
        except Exception as e:
            raise serializers.ValidationError({
                "network_error": f"Falha ao conectar com o TMDB: {str(e)}"
            })

        return super().create(validated_data)