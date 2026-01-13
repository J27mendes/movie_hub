from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator

class WatchlistItem(models.Model):
    STATUS_CHOICES = [
        ('planned', 'Planned'),
        ('watching', 'Watching'),
        ('watched', 'Watched'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='watchlist')
    tmdb_id = models.IntegerField()
    title = models.CharField(max_length=255)
    release_date = models.DateField(null=True, blank=True)
    poster_path = models.CharField(max_length=255, null=True, blank=True)
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='planned')
    rating = models.IntegerField(
        validators=[MinValueValidator(0), MaxValueValidator(10)], 
        null=True, blank=True
    )
    notes = models.TextField(null=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['user', 'tmdb_id'], name='unique_user_movie')
        ]

    def __str__(self):
        return f"{self.user.username} - {self.title}"