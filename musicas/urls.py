from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('musica/<int:musica_id>/', views.detalhe, name='detalhe'),
    path('musica/<int:musica_id>/tocar/', views.contar_reproducao, name='tocar'),
    path('nova/', views.cadastrar, name='cadastrar'),
]
