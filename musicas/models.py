from django.db import models


class Musica(models.Model):
    ESTILOS = [
        ('pop', '🎤 Pop'),
        ('rock', '🎸 Rock'),
        ('samba', '🥁 Samba'),
        ('mpb', '🎶 MPB'),
        ('sertanejo', '🤠 Sertanejo'),
        ('eletronica', '🎧 Eletrônica'),
        ('rap', '🎙️ Rap'),
    ]

    nome = models.CharField(max_length=50)
    artista = models.CharField(max_length=50)
    estilo = models.CharField(max_length=20, choices=ESTILOS)
    duracao = models.PositiveIntegerField(default=3)   # em minutos
    descricao = models.TextField(blank=True)
    reproducoes = models.PositiveIntegerField(default=0)

    class Meta:
        verbose_name = 'música'
        verbose_name_plural = 'músicas'

    def __str__(self):
        return f'{self.nome} ({self.artista})'
