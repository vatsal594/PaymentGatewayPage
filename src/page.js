(function () {
  // "To confirm" marks are hidden. Add #confirm to the address to see them.
  function marks() { document.body.classList.toggle('noq', location.hash !== '#confirm'); }
  marks(); window.addEventListener('hashchange', marks);
  // Review only: switch between the India and Global pages, staying at the same section
  var views = document.querySelectorAll('[data-view]'), btns = document.querySelectorAll('#pmbar button');
  function show(v) {
    var from = document.querySelector('[data-view]:not([hidden])'), at = -1;
    if (from.dataset.view !== v) [].forEach.call(from.children, function (s, n) { if (s.getBoundingClientRect().top < 200) at = n; });
    views.forEach(function (e) { e.hidden = e.dataset.view !== v; });
    btns.forEach(function (e) { e.setAttribute('aria-pressed', e.dataset.v === v); });
    if (at > 0) document.querySelector('[data-view]:not([hidden])').children[at].scrollIntoView({ behavior: 'instant' });
  }
  btns.forEach(function (e) { e.addEventListener('click', function () { show(e.dataset.v); }); });
  function fromHash() { if (location.hash === '#global') show('gl'); if (location.hash === '#india') show('in'); }
  show('in'); fromHash(); window.addEventListener('hashchange', fromHash);
  // Links within the page (the file uses a <base>, so handle them here)
  document.querySelectorAll('.pm-page a[href^="#"]').forEach(function (a) {
    a.addEventListener('click', function (e) { e.preventDefault(); document.querySelector(a.getAttribute('href')).scrollIntoView(); });
  });
  // Mockup only: links to other pages are off, so reviewers stay on this page
  var note = document.getElementById('pmnote'), timer;
  function stay(e) {
    var a = e.target.closest && e.target.closest('a[href]');
    if (!a || (a.getAttribute('href').charAt(0) === '#' && a.closest('.pm-page'))) return;
    e.preventDefault();
    note.textContent = 'Links to other pages are off in this mockup'; note.classList.add('on');
    clearTimeout(timer); timer = setTimeout(function () { note.classList.remove('on'); }, 2200);
  }
  document.addEventListener('click', stay, true); document.addEventListener('auxclick', stay, true);
  document.addEventListener('submit', function (e) { e.preventDefault(); }, true);
  // FAQ
  document.querySelectorAll('.schema-faq-question').forEach(function (e) {
    function t() { e.setAttribute('aria-expanded', e.parentNode.classList.toggle('is-open')); }
    e.onclick = t;
    e.onkeydown = function (k) { if (k.key === 'Enter' || k.key === ' ') { k.preventDefault(); t(); } };
  });
})();
