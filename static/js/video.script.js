document.addEventListener('DOMContentLoaded', function() {
    // Selecciona todos los modales
    const modals = document.querySelectorAll('.modal');

    modals.forEach(modal => {
        modal.addEventListener('hidden.bs.modal', function () {
            // Busca todos los iframes dentro del modal cerrado
            const iframes = modal.querySelectorAll('iframe');
            iframes.forEach(iframe => {
                // Reinicia el src para detener el video/juego
                const src = iframe.src;
                iframe.src = src;
            });
        });
    });
});