from django import forms
from .models import Musica


class MusicaForm(forms.ModelForm):
    class Meta:
        model = Musica
        fields = ['nome', 'artista', 'estilo', 'duracao', 'descricao']
        labels = {
            'nome': 'Nome da música',
            'artista': 'Artista ou banda',
            'estilo': 'Estilo musical',
            'duracao': 'Duração (em minutos)',
            'descricao': 'Sobre a música',
        }

    def clean_nome(self):
        nome = self.cleaned_data['nome'].strip()
        if len(nome) < 2:
            raise forms.ValidationError('O nome precisa ter pelo menos 2 letras.')
        if Musica.objects.filter(nome__iexact=nome).exists():
            raise forms.ValidationError('Essa música já está na playlist!')
        return nome

    def clean_duracao(self):
        duracao = self.cleaned_data['duracao']
        if duracao < 1:
            raise forms.ValidationError('A música precisa ter pelo menos 1 minuto.')
        if duracao > 15:
            raise forms.ValidationError('O máximo é 15 minutos por música.')
        return duracao
