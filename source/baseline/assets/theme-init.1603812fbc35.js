(function () {
  'use strict';
  var preference = 'system';
  try { preference = localStorage.getItem('dynanca.theme') || 'system'; } catch (_) {}
  if (['system', 'light', 'dark'].indexOf(preference) < 0) preference = 'system';
  document.documentElement.dataset.theme = preference;
}());
