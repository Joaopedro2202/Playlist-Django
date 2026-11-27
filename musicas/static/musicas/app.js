document.addEventListener('DOMContentLoaded', () => {

    // Evento: botão play/pause que troca o ícone
    const botao = document.querySelector('#botao-play');
    const status = document.querySelector('#status-player');
    const tempo = document.querySelector('#tempo');

    if (botao && status && tempo) {
        // "Memória de peixinho" do navegador: some quando a página recarrega
        let tocando = false;
        let segundos = 0;
        let relogio = null;

        // Duração da música (em minutos) vem do HTML, no atributo data-duracao
        const limite = Number(botao.dataset.duracao) * 60;

        function pausar() {
            tocando = false;
            clearInterval(relogio);
            botao.textContent = '▶️';
            botao.setAttribute('aria-label', 'Tocar');
            status.textContent = 'Pausado';
        }

        function tocar() {
            tocando = true;
            botao.textContent = '⏸️';
            botao.setAttribute('aria-label', 'Pausar');
            status.textContent = 'Tocando... 🎶';

            // A cada 1 segundo, soma 1 no tempo ouvido
            relogio = setInterval(() => {
                segundos += 1;
                tempo.textContent = segundos;

                if (segundos >= limite) {
                    pausar();
                    segundos = 0;
                    status.textContent = 'Música terminou! 🏁';
                }
            }, 1000);
        }

        botao.addEventListener('click', () => {
            if (tocando) {
                pausar();
            } else {
                tocar();
            }
        });
    }
});
