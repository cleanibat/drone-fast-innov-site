/* Drone Fast Innov — interactions (aucun suivi ici : GTM suit l'envoi du formulaire et les clics tel:) */
(function () {
  var d = document;
  d.documentElement.classList.add('js');

  // Menu mobile
  var burger = d.querySelector('.burger');
  if (burger) burger.addEventListener('click', function () {
    var open = d.body.classList.toggle('menu-open');
    burger.setAttribute('aria-expanded', open ? 'true' : 'false');
  });

  d.querySelectorAll('.mnav a').forEach(function (a) { a.addEventListener('click', function () { d.body.classList.remove('menu-open'); }); });
  // En-tête : plus opaque après le haut de page
  var onScroll = function () { d.body.classList.toggle('scrolled', window.scrollY > 10); };
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();

  // Apparition au défilement
  var els = d.querySelectorAll('.rv');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (en) { en.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }); }, { rootMargin: '0px 0px -6% 0px' });
    els.forEach(function (el) { io.observe(el); });
  } else els.forEach(function (el) { el.classList.add('in'); });

  // Avant / après : onglets
  d.querySelectorAll('[data-bav]').forEach(function (b) {
    var tabs = b.querySelectorAll('.ba-tab'), slides = b.querySelectorAll('.ba');
    tabs.forEach(function (t, k) { t.addEventListener('click', function () {
      tabs.forEach(function (x, j) { x.setAttribute('aria-selected', j === k ? 'true' : 'false'); });
      slides.forEach(function (x, j) { x.classList.toggle('on', j === k); });
    }); });
  });
  // Vidéo : pas de lecture automatique si l'utilisateur limite les animations
  if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) d.querySelectorAll('video[autoplay]').forEach(function (v) { v.removeAttribute('autoplay'); v.pause(); });

  // Carte de la zone (Leaflet chargé seulement quand la carte approche de l'écran)
  d.querySelectorAll('[data-zone]').forEach(function (el) {
    var z = JSON.parse(el.getAttribute('data-zone')), done = false;
    var load = function () {
      if (done) return; done = true;
      var css = d.createElement('link'); css.rel = 'stylesheet'; css.href = z.css; d.head.appendChild(css);
      var js = d.createElement('script'); js.src = z.js; js.onload = draw; d.head.appendChild(js);
    };
    var draw = function () {
      var L = window.L, map = L.map(el, { scrollWheelZoom: false, zoomSnap: 0.25, attributionControl: true }).setView(z.c, 9);
      L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', { maxZoom: 13,
        attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>' }).addTo(map);
      var circle = L.circle(z.c, { radius: z.r, color: '#d9261c', weight: 2, dashArray: '6 6', fillColor: '#d9261c', fillOpacity: 0.08 }).addTo(map);
      z.t.forEach(function (t) {
        L.circleMarker([t[1], t[2]], { radius: t[3] ? 5 : 3.5, color: '#fff', weight: 2, fillColor: '#111827', fillOpacity: 1 }).addTo(map)
          .bindTooltip(t[0], { permanent: !!t[3], direction: 'right', offset: [6, 0], className: 'town' + (t[3] ? ' main' : '') });
      });
      L.circleMarker(z.c, { radius: 9, color: '#fff', weight: 3, fillColor: '#d9261c', fillOpacity: 1 }).addTo(map)
        .bindTooltip('Base · ' + z.base, { permanent: true, direction: 'right', offset: [12, 0], className: 'base' });
      map.fitBounds(circle.getBounds(), { padding: [10, 10] });
      window.addEventListener('resize', function () { map.fitBounds(circle.getBounds(), { padding: [10, 10] }); });
    };
    if ('IntersectionObserver' in window) {
      var o = new IntersectionObserver(function (en) { if (en[0].isIntersecting) { o.disconnect(); load(); } }, { rootMargin: '400px' }); o.observe(el);
    } else load();
  });
  // Formulaire en étapes (sans JS : tout s'affiche et s'envoie normalement)
  var ERREURS = {
    formulaire: 'Il manque votre nom ou un numéro de téléphone valide.',
    taille: 'Vos photos étaient trop lourdes : la demande n’est pas partie. Renvoyez-la avec moins de photos.',
    envoi: 'L’envoi a échoué. Appelez-nous au 06 68 19 60 67 ou réessayez.'
  };
  var MAX_PHOTOS = 5, MAX_SIDE = 1600;
  function shrink(file) {
    return new Promise(function (ok) {
      if (!/^image\/(jpeg|png|webp|heic|heif)/i.test(file.type)) return ok(file.size < 6e6 ? file : null);
      var url = URL.createObjectURL(file), im = new Image();
      im.onload = function () {
        var r = Math.min(1, MAX_SIDE / Math.max(im.width, im.height)), c = d.createElement('canvas');
        c.width = Math.round(im.width * r); c.height = Math.round(im.height * r);
        c.getContext('2d').drawImage(im, 0, 0, c.width, c.height); URL.revokeObjectURL(url);
        c.toBlob(function (b) { ok(b ? new File([b], file.name.replace(/\.\w+$/, '') + '.jpg', { type: 'image/jpeg' }) : file); }, 'image/jpeg', 0.82);
      };
      im.onerror = function () { URL.revokeObjectURL(url); ok(file.size < 4e6 ? file : null); };
      im.src = url;
    });
  }
  d.querySelectorAll('form.devis').forEach(function (f) {
    var steps = f.querySelectorAll('.f-step'), bars = f.querySelectorAll('.progress span'), i = 0;
    var alertBox = f.querySelector('.f-alert'), started = false, stepNum = f.querySelector('.fc-step b');
    var t = f.querySelector('input[name="_t"]'); if (t) t.value = String(Date.now());
    var show = function (n, focus) {
      i = n;
      steps.forEach(function (s, k) { s.classList.toggle('active', k === n); });
      bars.forEach(function (b, k) { b.classList.toggle('on', k <= n); });
      if (stepNum) stepNum.textContent = String(n + 1);
      if (focus) {
        var first = steps[n].querySelector('input:not([type=hidden]):not([type=radio]), select, textarea');
        steps[n].setAttribute('tabindex', '-1');
        (first || steps[n]).focus({ preventScroll: true });
        var top = f.getBoundingClientRect().top;
        if (top < 70 || top > innerHeight * .6) window.scrollBy({ top: top - 90, behavior: 'smooth' });
      }
    };
    var valid = function (s) {
      var ok = true, err = s.querySelector('.f-err'), bad = null;
      s.querySelectorAll('[data-need-one]').forEach(function (g) { if (!g.querySelector('input:checked')) ok = false; });
      s.querySelectorAll('input:not([type=hidden]):not([type=file]):not([type=radio]),select,textarea').forEach(function (x) { if (!x.checkValidity()) { ok = false; bad = bad || x; } });
      if (err) err.classList.toggle('show', !ok);
      if (bad) bad.reportValidity();
      return ok;
    };
    f.querySelectorAll('[data-next]').forEach(function (b) { b.addEventListener('click', function () { if (valid(steps[i])) show(i + 1, true); }); });
    f.querySelectorAll('[data-prev]').forEach(function (b) { b.addEventListener('click', function () { show(i - 1, true); }); });
    // Étape 1 : passer automatiquement à la suite quand projet et bien sont choisis
    var s0 = steps[0];
    if (s0 && steps.length > 1) s0.addEventListener('change', function (e) {
      if (e.target.name === 'Bien' && s0.querySelector('input[name="Projet[]"]:checked')) setTimeout(function () { show(1, true); }, 220);
    });
    // Photos : 5 au maximum, réduites à 1 600 px avant l'envoi
    var input = f.querySelector('input[type=file]');
    if (input && window.DataTransfer) input.addEventListener('change', function () {
      var files = Array.prototype.slice.call(input.files, 0, MAX_PHOTOS);
      if (input.files.length > MAX_PHOTOS && alertBox) { alertBox.textContent = 'Seules les ' + MAX_PHOTOS + ' premières photos seront envoyées.'; alertBox.hidden = false; }
      Promise.all(files.map(shrink)).then(function (out) {
        var dt = new DataTransfer(); out.forEach(function (x) { if (x) dt.items.add(x); }); input.files = dt.files;
      });
    });
    f.addEventListener('submit', function (e) {
      for (var k = 0; k < steps.length; k++) if (!valid(steps[k])) { e.preventDefault(); show(k, true); return; }
      if (started) { e.preventDefault(); return; } started = true;
      var b = f.querySelector('[type=submit]'); if (b) { b.disabled = true; b.textContent = 'Envoi en cours…'; }
      // Aperçu GitHub Pages : pas de PHP, on montre simplement la page de remerciement
      if (f.dataset.preview) { e.preventDefault(); location.href = f.dataset.preview; }
    });
    // ?erreur=… renvoyé par contact.php
    var er = new URLSearchParams(location.search).get('erreur');
    if (er && alertBox) { alertBox.textContent = ERREURS[er] || ERREURS.envoi; alertBox.hidden = false; }
    show(0, false);
  });
})();

/* Origine du clic publicitaire (gclid, utm_*) conservée 90 jours et jointe au formulaire */
(function () {
  try {
    var q = new URLSearchParams(location.search), now = Date.now(), K = 'dfi_src', saved = JSON.parse(localStorage.getItem(K) || 'null');
    var utm = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_term'].map(function (k) { return q.get(k) ? k.slice(4) + '=' + q.get(k) : ''; }).filter(Boolean).join('&');
    if (q.get('gclid') || q.get('gbraid') || q.get('wbraid') || utm) { saved = { g: q.get('gclid') || q.get('gbraid') || q.get('wbraid') || '', u: utm, t: now }; localStorage.setItem(K, JSON.stringify(saved)); }
    if (saved && now - saved.t < 90 * 864e5) document.querySelectorAll('form.devis').forEach(function (f) {
      if (f.gclid) f.gclid.value = saved.g; if (f.utm) f.utm.value = saved.u;
    });
  } catch (e) {}
})();
