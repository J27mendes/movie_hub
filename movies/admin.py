from django.contrib import admin
from .models import WatchlistItem

@admin.register(WatchlistItem)
class WatchlistAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'status', 'created_at') 
    list_filter = ('status', 'user', 'created_at')
    search_fields = ('title', 'tmdb_id')
    readonly_fields = ('created_at', 'updated_at')