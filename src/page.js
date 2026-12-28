(function () {
  var b = document.body, q = document.getElementById('pmq');
  // Review bar only: not needed in WordPress
  function view(x) {
    b.classList.remove('v-in', 'v-gl'); b.classList.add('v-' + x);
    document.querySelectorAll('#pmbar [data-v]').forEach(function (e) { e.setAttribute('aria-pressed', e.dataset.v === x); });
  }
  document.querySelectorAll('#pmbar [data-v]').forEach(function (e) { e.onclick = function () { view(e.dataset.v); }; });
  b.classList.add('noq');
  q.onclick = function () { q.textContent = b.classList.toggle('noq') ? 'Show "confirm" labels' : 'Hide "confirm" labels'; };
  view(location.hash === '#global' ? 'gl' : 'in');
  // Links within the page (the file uses a <base>, so handle them here)
  document.querySelectorAll('.pm-page a[href^="#"]').forEach(function (a) {
    a.addEventListener('click', function (e) { e.preventDefault(); document.querySelector(a.getAttribute('href')).scrollIntoView(); });
  });
  // FAQ
  document.querySelectorAll('.schema-faq-question').forEach(function (e) {
    function t() { e.setAttribute('aria-expanded', e.parentNode.classList.toggle('is-open')); }
    e.onclick = t;
    e.onkeydown = function (k) { if (k.key === 'Enter' || k.key === ' ') { k.preventDefault(); t(); } };
  });
})();
