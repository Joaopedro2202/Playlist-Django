from django.shortcuts import render, get_object_or_404, redirect
from django.views.decorators.http import require_POST
from .forms import MusicaForm
from .models import Musica


def home(request):
    # Estado na SESSÃO: quantas vezes este visitante abriu a playlist
    entradas = request.session.get('entradas', 0) + 1
    request.session['entradas'] = entradas

    # Estado no BANCO DE DADOS: todas as músicas
    musicas = Musica.objects.all()
    return render(request, 'musicas/home.html', {
        'musicas': musicas,
        'entradas': entradas,
    })


def detalhe(request, musica_id):
    musica = get_object_or_404(Musica, id=musica_id)
    return render(request, 'musicas/detalhe.html', {'musica': musica})


@require_POST
def contar_reproducao(request, musica_id):
    musica = get_object_or_404(Musica, id=musica_id)
    musica.reproducoes += 1
    musica.save()
    return redirect('detalhe', musica_id=musica.id)


def cadastrar(request):
    if request.method == 'POST':
        form = MusicaForm(request.POST)
        if form.is_valid():
            musica = form.save()
            return redirect('detalhe', musica_id=musica.id)
    else:
        form = MusicaForm()

    return render(request, 'musicas/cadastrar.html', {'form': form})
