/**
 * FINTRADE SOLUTIONS — Utilitaires formulaires admin (toast, etc.)
 */

(function (global) {
  function showToast(message, type) {
    type = type || 'success';
    var existing = document.querySelector('.toast');
    if (existing) existing.remove();
    var el = document.createElement('div');
    el.className = 'toast ' + type;
    el.setAttribute('role', 'alert');
    el.textContent = message;
    document.body.appendChild(el);
    setTimeout(function () {
      el.remove();
    }, 3000);
  }

  global.showToast = showToast;
})(typeof window !== 'undefined' ? window : this);
