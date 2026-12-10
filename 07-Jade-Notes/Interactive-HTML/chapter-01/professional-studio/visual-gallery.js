(() => {
    'use strict';
    function init() {
        const gallery = document.getElementById('visual-gallery');
        const dialog = gallery?.querySelector('.vg-dialog');
        if (!dialog || typeof dialog.showModal !== 'function') return;
        const preview = dialog.querySelector('img');
        const caption = dialog.querySelector('.vg-dialog-caption');
        const close = dialog.querySelector('.vg-close');
        let opener;
        for (const thumbnail of gallery.querySelectorAll('figure img')) {
            const button = document.createElement('button');
            button.type = 'button';
            button.className = 'vg-zoom';
            button.setAttribute('aria-label', 'بزرگ‌نمایی: ' + thumbnail.alt);
            thumbnail.before(button);
            button.append(thumbnail);
            button.addEventListener('click', () => {
                opener = button;
                preview.src = thumbnail.src;
                preview.alt = thumbnail.alt;
                preview.classList.toggle('vg-pixel-preview', Boolean(thumbnail.closest('.vg-digit')));
                caption.textContent = thumbnail.closest('figure').querySelector('figcaption').textContent;
                dialog.showModal();
                close.focus();
            });
        }
        close.addEventListener('click', () => dialog.close());
        dialog.addEventListener('close', () => opener?.focus());
    }
    window.addEventListener('DOMContentLoaded', init);
})();
