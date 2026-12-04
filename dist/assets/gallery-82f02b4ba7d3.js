(() => {
  'use strict';
  const en = document.documentElement.lang === 'en';
  const dialog = document.querySelector('#gallery-view');
  // With scripting disabled, the browser renders the same authored media natively.
  // In interactive mode, activate a frame shortly before it enters the viewport.
  function reveal(frame) {
    const fallback = frame.querySelector('noscript[data-lazy-media]');
    if (!fallback) return;
    const content = document.createElement('template');
    content.innerHTML = fallback.textContent;
    fallback.replaceWith(content.content);
  }
  const observer = 'IntersectionObserver' in window ? new IntersectionObserver(entries => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        reveal(entry.target);
        observer.unobserve(entry.target);
      }
    });
  }, {rootMargin:'160px 0px'}) : null;
  document.querySelectorAll('noscript[data-lazy-media]').forEach(fallback => {
    const frame = fallback.parentElement;
    if (observer) observer.observe(frame);
    else reveal(frame);
  });
  document.addEventListener('focusin', event => {
    const frame = event.target.closest('[data-enlarge],.film-player,.product-visual');
    if (frame) reveal(frame);
  });
  let origin;
  if (dialog && typeof dialog.showModal === 'function') {
    const image = document.createElement('img');
    dialog.querySelector('.full-image').append(image);
    const description = dialog.querySelector('p');
    document.querySelectorAll('a[data-enlarge]').forEach(link => {
      link.addEventListener('click', event => {
        if (event.button || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
        event.preventDefault();
        origin = link;
        reveal(link);
        const thumb = link.querySelector('img');
        image.src = link.href;
        image.alt = thumb.alt;
        description.textContent = link.closest('figure').querySelector('figcaption').textContent;
        dialog.showModal();
        dialog.querySelector('button').focus();
      });
    });
    dialog.querySelector('button').addEventListener('click', () => dialog.close());
    dialog.addEventListener('click', event => {
      if (event.target !== dialog) return;
      const rect = dialog.getBoundingClientRect();
      if (event.clientX < rect.left || event.clientX > rect.right || event.clientY < rect.top || event.clientY > rect.bottom) dialog.close();
    });
    dialog.addEventListener('close', () => {image.removeAttribute('src');if (origin) origin.focus({preventScroll:true});});
  }
  document.addEventListener('play', event => {
    if (event.target.tagName === 'VIDEO') document.querySelectorAll('video').forEach(video => {if (video !== event.target && !video.paused) video.pause();});
  }, true);
  document.querySelectorAll('[data-copy]').forEach(button => {
    button.hidden = false;
    button.addEventListener('click', async () => {
      const account = document.getElementById(button.dataset.copy);
      const status = document.getElementById('copy-status');
      try {
        await navigator.clipboard.writeText(account.textContent.trim());
        status.textContent = (en ? 'Account number copied for ' : 'Nomor rekening disalin untuk ') + button.dataset.owner + '.';
      } catch {
        const range = document.createRange();
        range.selectNodeContents(account);
        const selection = window.getSelection();
        selection.removeAllRanges();selection.addRange(range);
        status.textContent = en ? 'The number is selected. Use the Copy command on your device.' : 'Nomor sudah dipilih. Gunakan perintah Salin pada perangkat Anda.';
      }
    });
  });
})();
