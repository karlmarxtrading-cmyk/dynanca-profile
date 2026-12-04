(function () {
  'use strict';
  var root = document.documentElement;
  var select = document.getElementById('theme');
  var preference = root.dataset.theme || 'system';
  if (select) {
    select.value = preference;
    select.closest('.theme-control').hidden = false;
    select.addEventListener('change', function () {
      preference = select.value;
      root.dataset.theme = preference;
      try { localStorage.setItem('dynanca.theme', preference); } catch (_) {}
    });
  }
  // System colors are CSS media-query driven, including changes while open.
  window.addEventListener('storage', function (event) {
    if (event.key !== 'dynanca.theme' && event.key !== null) return;
    var value = event.newValue;
    if (['system', 'light', 'dark'].indexOf(value) < 0) value = 'system';
    root.dataset.theme = value;
    if (select) select.value = value;
  });
  function validHash() {
    try {
      var id = decodeURIComponent(location.hash.slice(1));
      return id && document.getElementById(id) ? location.hash : '';
    } catch (_) { return ''; }
  }
  function updateLocaleLinks() {
    document.querySelectorAll('[data-locale-root]').forEach(function (link) {
      link.href = link.dataset.localeRoot + (root.dataset.page === 'home' ? validHash() : '');
    });
  }
  updateLocaleLinks();
  window.addEventListener('hashchange', updateLocaleLinks);
  var menu = document.getElementById('mobile-menu');
  if (menu) {
    var summary = menu.querySelector('summary');
    menu.addEventListener('toggle', function () {
      summary.setAttribute('aria-label', menu.open ? summary.dataset.closeLabel : summary.dataset.openLabel);
    });
    menu.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && menu.open) {
        event.preventDefault();
        menu.open = false;
        summary.focus();
      }
    });
    menu.querySelectorAll('a').forEach(function (link) {
      link.addEventListener('click', function (event) {
        if (event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
        var targetUrl = new URL(link.href);
        var target = document.getElementById(targetUrl.hash.slice(1));
        menu.open = false;
        if (target && targetUrl.pathname === location.pathname) {
          requestAnimationFrame(function () { target.focus({preventScroll: true}); target.scrollIntoView(); });
        }
      });
    });
    window.matchMedia('(min-width: 1200px)').addEventListener('change', function (event) {
      if (event.matches) menu.open = false;
    });
  }
}());
