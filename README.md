# 🎵 Playlist Django

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.x-092E20?logo=django&logoColor=white)
![Licença](https://img.shields.io/badge/licença-MIT-green)
![Nível](https://img.shields.io/badge/nível-iniciante-1ed760)

> Um site de playlist de músicas feito com **Django** para aprender programação web na prática.
> Este projeto é uma adaptação do **“Fliperama Django”** da apostila **“Construindo o Fliperama Django”**, usando o tema **🎵 Playlist** (tema 9 da lista de temas).

<!-- Dica: tire um print da página inicial, salve em docs/preview.png e descomente a linha abaixo -->
<!-- ![Prévia da Playlist Django](docs/preview.png) -->

---

## ✨ O que o site faz

- 🎶 **Lista as músicas** da playlist em cartões coloridos
- 🔎 **Abre a página de cada música** com artista, estilo, duração e descrição
- 🔁 **Conta reproduções** de cada música (e guarda no banco de dados)
- ⏯️ **Tocador com botão play/pause** que troca o ícone e conta o tempo ouvindo, direto no navegador
- ➕ **Adiciona músicas novas**, com um formulário que confere as respostas
- 🎟️ **Conta quantas vezes** você abriu a playlist (usando a sessão)

---

## 🔄 Do Fliperama para a Playlist

| No Fliperama (apostila) | Na Playlist (este projeto) |
|---|---|
| App `jogos` | App `musicas` |
| Model `Jogo` | Model `Musica` |
| Lista de escolha `GENEROS` | Lista de escolha `ESTILOS` (estilo musical) |
| Contador `estrelas` | Contador `reproducoes` |
| View `dar_estrela` | View `contar_reproducao` |
| Minijogo de cliques (JS) | Botão play/pause que troca o ícone (JS) |
| Validação: 1 a 8 jogadores | Validação: duração de 1 a 15 minutos |
| Tema neon roxo/azul | Tema escuro verde/roxo |

---

## 🧱 Bases tecnológicas praticadas

| Base | Onde aparece no projeto |
|---|---|
| **Renderização de HTML** | `render()` transforma templates em páginas |
| **Templates e estilização** | `base.html`, `home.html` e `style.css` (tema verde e roxo) |
| **Componentes** | `_card.html` e `_menu.html`, usados com `{% include %}` |
| **Estados** | Banco de dados (músicas e reproduções), sessão (entradas) e variáveis JavaScript (`tocando` e `segundos` do tocador) |
| **Roteamento e navegação** | `urls.py`, rotas com parâmetro, `{% url %}`, menu e links |
| **Eventos** | Botão play/pause em JavaScript e botão “Contar uma reprodução” (POST) |
| **Formulários e validação** | `MusicaForm` com regras `clean_nome` e `clean_duracao` |

---

## 🛠️ Tecnologias

- [Python](https://www.python.org/) 3.10 ou superior
- [Django](https://www.djangoproject.com/) 5.x
- HTML, CSS e JavaScript puros (sem frameworks de front-end)
- SQLite (já vem com o Django)

---

## 🚀 Como rodar o projeto

> Antes de começar, confira se o Python está instalado: abra o terminal e digite `python --version`. Precisa ser 3.10 ou mais novo.
> No Windows, use o **terminal do VS Code (PowerShell)** ou o **CMD**, sempre **dentro da pasta do projeto**.

```bash
# 1. Clone o repositório
git clone https://github.com/Joaopedro2202/playlist-django.git
cd playlist-django

# 2. Crie e ative o ambiente virtual
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# Windows (CMD):
venv\Scripts\activate
# Linux ou Mac:
source venv/bin/activate

# 3. Instale as dependências
pip install -r requirements.txt

# 4. Crie o banco de dados
python manage.py migrate

# 5. (Opcional) Carregue algumas músicas de exemplo
python manage.py loaddata exemplos

# 6. (Opcional) Crie um usuário para entrar no painel /admin
python manage.py createsuperuser

# 7. Ligue a playlist!
python manage.py runserver
```

Abra **http://127.0.0.1:8000** no navegador. 🎉
Para desligar o servidor, aperte **Ctrl + C** no terminal.

> Se você pulou o passo 5, a página inicial começa vazia. Adicione músicas em **/nova/** ou pelo painel **/admin/**.

> ⚠️ No PowerShell, se aparecer um erro dizendo que a execução de scripts está desabilitada ao ativar o venv, rode uma vez `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` e tente de novo. Ou use o CMD.

---

## 🗺️ Rotas do site

| Endereço | O que mostra | Apelido (`name`) |
|---|---|---|
| `/` | Lista de músicas | `home` |
| `/musica/<id>/` | Detalhes de uma música | `detalhe` |
| `/musica/<id>/tocar/` | Conta uma reprodução (somente POST) | `tocar` |
| `/nova/` | Formulário para adicionar música | `cadastrar` |
| `/admin/` | Painel de administração | — |

---

## 🧪 Testando a validação

Abra **http://127.0.0.1:8000/nova/** e tente:

| O que digitar | O que deve acontecer |
|---|---|
| Tudo vazio | Erros de campo obrigatório |
| Nome: `A` | “O nome precisa ter pelo menos 2 letras.” |
| Nome de uma música que já existe (ex.: `aquarela`) | “Essa música já está na playlist!” |
| Duração: `0` | “A música precisa ter pelo menos 1 minuto.” |
| Duração: `20` | “O máximo é 15 minutos por música.” |
| Duração: `-3` | Erro: o número precisa ser maior ou igual a zero |
| Nome: `Minha Música`, artista: `Eu`, estilo: Pop, duração: `4` | ✅ Sucesso! Você vai direto para a página da música |

---

## 📁 Estrutura do projeto

```
playlist-django/
├── manage.py
├── requirements.txt
├── playlist/                # configurações do projeto
│   ├── settings.py
│   └── urls.py
└── musicas/                 # app principal
    ├── models.py            # model Musica
    ├── views.py             # home, detalhe, contar_reproducao, cadastrar
    ├── urls.py              # rotas do app
    ├── forms.py             # MusicaForm e validações
    ├── admin.py
    ├── migrations/          # plano de criação da tabela no banco
    ├── fixtures/
    │   └── exemplos.json    # músicas de exemplo (loaddata)
    ├── templates/musicas/
    │   ├── base.html
    │   ├── home.html
    │   ├── detalhe.html
    │   ├── cadastrar.html
    │   ├── _card.html       # componente: cartão da música
    │   └── _menu.html       # componente: menu
    └── static/musicas/
        ├── style.css
        └── app.js           # botão play/pause
```

---

## 🐞 Se algo deu errado

| Sintoma | Provável causa |
|---|---|
| `No module named 'django'` | O ambiente virtual não está ativado (falta o `(venv)` no começo da linha) ou faltou o `pip install -r requirements.txt`. |
| `no such table: musicas_musica` | Faltou rodar `python manage.py migrate`. |
| `TemplateDoesNotExist` | Confira a pasta `musicas/templates/musicas/` e se `'musicas'` está em `INSTALLED_APPS`. |
| A página aparece sem cores | Confira `musicas/static/musicas/style.css` e reinicie o servidor. |
| `NoReverseMatch` | O apelido usado em `{% url '...' %}` não existe em `urls.py`. |
| Erro 403 CSRF | Faltou o `{% csrf_token %}` dentro do `<form>`. |
| O botão play/pause não reage | Aperte **F12**, abra o **Console** e veja se o `app.js` carregou. |

---

## 🚀 Desafios para continuar

- [ ] **Mais tocadas:** mostrar as músicas da mais reproduzida à menos reproduzida (`order_by('-reproducoes')`)
- [ ] **Remover música:** rota com POST usando `musica.delete()`
- [ ] **Busca:** filtrar músicas por nome ou artista com `nome__icontains`
- [ ] **Filtro por estilo:** links no menu para cada estilo musical
- [ ] **Novo componente:** um `_botao.html` reutilizável
- [ ] **Tempo total:** somar a duração de todas as músicas da playlist

---

## 🤝 Como contribuir

1. Faça um *fork* do projeto
2. Crie uma branch: `git checkout -b minha-melhoria`
3. Faça o commit: `git commit -m "Adiciona minha melhoria"`
4. Envie para o GitHub: `git push origin minha-melhoria`
5. Abra um *Pull Request*

---

## 📄 Licença

Este projeto está sob a licença **MIT**. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

---

Feito com 💚 e Django, baseado na apostila “Construindo o Fliperama Django”.
