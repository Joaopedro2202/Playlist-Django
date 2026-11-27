from django.contrib import admin
from .models import Musica


@admin.register(Musica)
class MusicaAdmin(admin.ModelAdmin):
    list_display = ('nome', 'artista', 'estilo', 'duracao', 'reproducoes')
    list_filter = ('estilo',)
    search_fields = ('nome', 'artista')
