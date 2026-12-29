(function () {
  // "To confirm" marks are hidden. Add #confirm to the address to see them.
  function marks() { document.body.classList.toggle('noq', location.hash !== '#confirm'); }
  marks(); window.addEventListener('hashchange', marks);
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
