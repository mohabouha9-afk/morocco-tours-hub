// Morocco Tours Hub — front-end behaviour
(function () {
  // Header shadow on scroll
  var header = document.querySelector(".site-header");
  function onScroll() {
    if (!header) return;
    var scrolled = window.scrollY > 10;
    header.style.boxShadow = scrolled ? "0 6px 20px rgba(14,42,65,.08)" : "none";
    header.classList.toggle("is-scrolled", scrolled);
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  // Close mobile nav when clicking the backdrop
  var mnav = document.getElementById("mnav");
  if (mnav) {
    mnav.addEventListener("click", function (e) {
      if (e.target === mnav) mnav.classList.remove("open");
    });
  }
})();

// Gallery lightbox
(function () {
  var items = Array.prototype.slice.call(document.querySelectorAll(".gallery__item[data-lightbox]"));
  if (!items.length) return;
  var srcs = items.map(function (a) { return a.getAttribute("href"); });
  var i = 0;

  var box = document.createElement("div");
  box.className = "lightbox";
  box.innerHTML =
    '<button class="lightbox__btn lightbox__close" aria-label="Close">' +
      '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg></button>' +
    '<button class="lightbox__btn lightbox__prev" aria-label="Previous">' +
      '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M15 6l-6 6 6 6"/></svg></button>' +
    '<img alt="Tour photo">' +
    '<button class="lightbox__btn lightbox__next" aria-label="Next">' +
      '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 6l6 6-6 6"/></svg></button>' +
    '<div class="lightbox__count"></div>';
  document.body.appendChild(box);

  var imgEl = box.querySelector("img");
  var countEl = box.querySelector(".lightbox__count");
  function show(n) { i = (n + srcs.length) % srcs.length; imgEl.src = srcs[i]; countEl.textContent = (i + 1) + " / " + srcs.length; }
  function open(n) { show(n); box.classList.add("open"); document.body.style.overflow = "hidden"; }
  function close() { box.classList.remove("open"); document.body.style.overflow = ""; }

  items.forEach(function (a, idx) {
    a.addEventListener("click", function (e) { e.preventDefault(); open(idx); });
  });
  box.querySelector(".lightbox__close").addEventListener("click", close);
  box.querySelector(".lightbox__prev").addEventListener("click", function (e) { e.stopPropagation(); show(i - 1); });
  box.querySelector(".lightbox__next").addEventListener("click", function (e) { e.stopPropagation(); show(i + 1); });
  box.addEventListener("click", function (e) { if (e.target === box) close(); });
  document.addEventListener("keydown", function (e) {
    if (!box.classList.contains("open")) return;
    if (e.key === "Escape") close();
    else if (e.key === "ArrowLeft") show(i - 1);
    else if (e.key === "ArrowRight") show(i + 1);
  });
})();

// Contact / enquiry form -> opens WhatsApp with the details pre-filled.
// (Browser validates required fields before this runs.)
function moroccoForm(form) {
  var wa = form.getAttribute("data-wa") || "";
  var lines = [];
  var fields = form.querySelectorAll(".form-field");
  for (var i = 0; i < fields.length; i++) {
    var ctrl = fields[i].querySelector("input, textarea, select");
    if (!ctrl) continue;
    var val = (ctrl.value || "").trim();
    if (!val) continue;
    var label = fields[i].querySelector("label");
    lines.push((label ? label.textContent.trim() + ": " : "") + val);
  }
  var body = "Hello Morocco Tours Hub,\n\n" + lines.join("\n");
  if (wa) window.open("https://wa.me/" + wa + "?text=" + encodeURIComponent(body), "_blank");
  var msg = form.querySelector("#formMsg");
  if (msg) {
    msg.style.display = "block";
    msg.textContent = "Opening WhatsApp to send your message — if it doesn't open, write to us at +212 621 460 083.";
  }
  return false;
}


/* Homepage destinations (phone): one arrow slides to the next group of cards; at the end it turns round and goes back */
(function () {
  var btn = document.querySelector('.hdest__arrow');
  if (!btn) return;
  var list = document.getElementById(btn.getAttribute('aria-controls'));
  if (!list) return;
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function atEnd() { return list.scrollLeft >= list.scrollWidth - list.clientWidth - 2; }
  function update() {
    var back = atEnd();
    btn.classList.toggle('is-back', back);
    btn.setAttribute('aria-label', back ? 'Back to first destinations' : 'More destinations');
  }
  btn.addEventListener('click', function () {
    var behavior = reduce ? 'auto' : 'smooth';
    if (atEnd()) list.scrollTo({ left: 0, behavior: behavior });
    else list.scrollBy({ left: list.clientWidth + 12, behavior: behavior });
  });
  list.addEventListener('scroll', update, { passive: true });
  window.addEventListener('resize', update);
  update();
})();

/* Homepage tour sliders (desert tours, day excursions): prev/next arrows move one view of cards; each arrow hides at its end */
(function () {
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.querySelectorAll('.htours__track').forEach(function (track) {
    var prev = track.querySelector('.htours__nav--prev');
    var next = track.querySelector('.htours__nav--next');
    if (!prev || !next) return;
    var list = document.getElementById(next.getAttribute('aria-controls'));
    if (!list) return;
    function step(dir) {
      list.scrollBy({ left: dir * (list.clientWidth + 20), behavior: reduce ? 'auto' : 'smooth' });
    }
    function update() {
      prev.disabled = list.scrollLeft <= 6;
      next.disabled = list.scrollLeft >= list.scrollWidth - list.clientWidth - 6;
    }
    prev.addEventListener('click', function () { step(-1); });
    next.addEventListener('click', function () { step(1); });
    list.addEventListener('scroll', update, { passive: true });
    window.addEventListener('resize', update);
    update();
  });
})();

/* homepage footer: link lists are open on tablet/laptop, tap-to-open on phones */
(function () {
  var cols = document.querySelectorAll('.hfoot__col');
  if (!cols.length) return;
  var wide = window.matchMedia('(min-width: 768px)');
  function sync() { cols.forEach(function (d) { d.open = wide.matches; }); }
  cols.forEach(function (d) {
    d.addEventListener('toggle', function () { if (wide.matches && !d.open) d.open = true; });
  });
  if (wide.addEventListener) wide.addEventListener('change', sync); else wide.addListener(sync);
  sync();
})();

/* day-trip pages: hide the phone booking bar while the booking box itself is on screen */
(function () {
  var bar = document.querySelector('.dt-mbar'), box = document.querySelector('.dt-book');
  if (!bar || !box || !('IntersectionObserver' in window)) return;
  new IntersectionObserver(function (e) { bar.classList.toggle('is-hidden', e[0].isIntersecting); }).observe(box);
})();

/* day-trip route map: real map (OpenStreetMap via Leaflet) + our route along the real roads,
   gold icon pins with labels, a drive-time tag and an 8-point star compass (N/E/S/W).
   Data lives in each figure's <script type="application/json" class="rmap__data"> (built by .claude/tools/route-map.mjs). */
(function () {
  var maps = document.querySelectorAll('.rmap');
  if (!maps.length || !window.L) return;
  var I = {
    hotel: '<path d="M3 18V8M3 13h18v5M21 18v-5a3 3 0 00-3-3h-7v3"/><circle cx="7" cy="10.5" r="1.8"/>',
    helmet: '<path d="M4 15a8 8 0 0116 0v2H4z"/><path d="M12 7v4M4 15h8"/>',
    tea: '<path d="M5 9h11v5a5 5 0 01-5 5h-1a5 5 0 01-5-5z"/><path d="M16 11h1.5a2 2 0 010 4H16M9 3c0 1.5 1.5 1.5 1.5 3M12.5 3c0 1.5 1.5 1.5 1.5 3"/>',
    view: '<path d="M3 19l6-8 4 5 3-3 5 6z"/><circle cx="17" cy="7" r="2.2"/>',
    pass: '<path d="M2 19l7-11 4 6 2-3 7 8z"/><path d="M9 8l1.5 3"/>',
    kasbah: '<path d="M4 20V9l2-1.5L8 9v-3h3v3l1-1 1 1V6h3v3l2-1.5L20 9v11z"/><path d="M10 20v-4h4v4M7 12h1M16 12h1"/>',
    film: '<rect x="3" y="9" width="18" height="11" rx="1.5"/><path d="M3 9l2.5-4.5L21 4.5 21 9M8 4.6L6.8 9M13 4.5l-1.2 4.5M18 4.5L16.8 9"/>',
    quad: '<circle cx="6.5" cy="16.5" r="3"/><circle cx="17.5" cy="16.5" r="3"/><path d="M9.5 16.5h5M6.5 13.5L9 8h5l3.5 5.5M12 8V5.5"/>',
    tent: '<path d="M3 20L12 5l9 15z"/><path d="M12 5v15M9 20l3-5 3 5"/>',
    river: '<path d="M3 8c3-2 5 2 9 0s6-2 9 0M3 13c3-2 5 2 9 0s6-2 9 0M3 18c3-2 5 2 9 0s6-2 9 0"/>',
    falls: '<path d="M4 4h16M7 4v9M12 4v12M17 4v9"/><path d="M4 19c2.5-1.5 5-1.5 8 0s5.5 1.5 8 0"/>',
    peak: '<path d="M3 20l6.5-11 3.5 5 2.5-3.5L21 20z"/><path d="M8 11.5l1.5-2.5 1.5 2"/>',
    port: '<path d="M3 15h18l-2.5 4h-13z"/><path d="M12 4v11M12 5l6 7h-6"/>',
    balloon: '<path d="M12 3a6.5 6.5 0 00-6.5 6.5c0 3.6 3.6 6.5 5 7.5h3c1.4-1 5-3.9 5-7.5A6.5 6.5 0 0012 3z"/><path d="M12 3c-2 2-2.5 4.5-2.5 6.5S10.5 15 10.5 17M12 3c2 2 2.5 4.5 2.5 6.5S13.5 15 13.5 17"/><rect x="10" y="18.5" width="4" height="2.5" rx=".5"/>',
    minaret: '<path d="M9 21V8h6v13M8 8h8M10 8V5.5h4V8M12 5.5V3"/><path d="M5 21h14M11 14h2v3h-2z"/>',
    lantern: '<path d="M12 2v2M9 4h6l1 4H8z"/><path d="M8 8c-1 3-1 7 0 10h8c1-3 1-7 0-10"/><path d="M10 18l-.5 2.5h5L14 18M12 10v6"/>',
    square: '<path d="M3 10l2-5h14l2 5"/><path d="M3 10c0 1.4 1.3 2 2.6 2S8 11.4 8 10c0 1.4 1.4 2 2.7 2S13 11.4 13 10c0 1.4 1.4 2 2.7 2s2.6-.6 2.6-2"/><path d="M5 12v9M19 12v9M3 21h18"/>',
    souk: '<path d="M5 8h14l-1.2 12H6.2z"/><path d="M9 10V6a3 3 0 016 0v4"/>',
    arch: '<path d="M4 21V10a8 8 0 0116 0v11"/><path d="M8 21v-9a4 4 0 018 0v9M2 21h20"/>',
    city: '<path d="M3 21h18M5 21v-9h6v9M13 21V6l6 3v12"/><path d="M7.5 15h1M7.5 18h1M15.5 12h1M15.5 15h1M15.5 18h1"/>',
    spa: '<path d="M4 15h16v1a5 5 0 01-5 5H9a5 5 0 01-5-5z"/><path d="M8 11c0-1.5 1.2-1.5 1.2-3S8 6.5 8 5M12 11c0-1.5 1.2-1.5 1.2-3S12 6.5 12 5M16 11c0-1.5 1.2-1.5 1.2-3S16 6.5 16 5"/>',
    tagine: '<path d="M3 17h18M5 17a7 7 0 0114 0"/><path d="M12 6.5V4.5M10.5 4.5h3M8.5 13.5c1-1.8 2-2.7 3.5-3"/><path d="M6 19.5h12"/>',
    garden: '<path d="M12 21v-8"/><path d="M12 13c-4 0-6-3-6-6 3 0 6 2 6 6zM12 11c0-4 2.5-7 6-7 0 3.5-2.5 7-6 7z"/><path d="M6 21h12"/>',
    ruins: '<path d="M3 20h18M5 20V9h3v11M10 20v-6h4v6M16 20V6h3v14"/><path d="M5 9l1.5-2L8 9M16 6l1.5-2L19 6"/>',
    dome: '<path d="M4 20h16M6 20v-6h12v6"/><path d="M6 14a6 6 0 0112 0M12 8V5.5M11 5.5h2"/><path d="M10 20v-3h4v3"/>',
    plane: '<path d="M10.5 4.5c0-1 .7-2 1.5-2s1.5 1 1.5 2v5l7 4v2l-7-2v4l2 1.5V20l-3.5-1L8.5 20v-1.5l2-1.5v-4l-7 2v-2l7-4z"/>',
    camel: '<path d="M3 20v-6l2-3h2l2 2 2-4h2l2 4 2-2 1.5 1.5L21 9"/><path d="M5 20v-4M9 20v-5M15 20v-5M18 20v-6"/>',
    fossil: '<path d="M12 12.5a1 1 0 011 1 2 2 0 01-2 2 3 3 0 01-3-3 4 4 0 014-4 5 5 0 015 5 6 6 0 01-6 6 7 7 0 01-7-7 8 8 0 018-8"/>',
    palm: '<path d="M12 21c0-5 .5-9 1-12"/><path d="M13 9c-1.5-2.5-4.5-3.5-8-2.5M13 9c1-2.8 4-4.2 7.5-3.5M13 9c-3 0-5.5 1.5-6.5 4.5M13 9c3 .2 5.3 1.8 6 4.5M13 9c0-2.5-1-4.5-3-6"/><path d="M8 21h9"/>'
  };
  function svg(n) { return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + (I[n] || '') + '</svg>'; }
  function star() {
    var d = '';
    for (var i = 0; i < 16; i++) { var a = -Math.PI / 2 + i * Math.PI / 8, r = i % 2 ? 9 : 17; d += (i ? 'L' : 'M') + (24 + Math.cos(a) * r).toFixed(1) + ' ' + (24 + Math.sin(a) * r).toFixed(1); }
    return '<svg viewBox="0 0 48 48" aria-hidden="true"><path d="' + d + 'Z" class="rmap-compass__star"/><path d="M24 7l3.5 17H20.5z" class="rmap-compass__n"/><circle cx="24" cy="24" r="2.6" fill="#fff"/></svg>';
  }
  var touch = window.matchMedia('(hover: none)').matches;
  maps.forEach(function (fig) {
    var el = fig.querySelector('.rmap__map'), raw = fig.querySelector('.rmap__data');
    if (!el || !raw) return;
    var data = JSON.parse(raw.textContent), ll = function (p) { return [p[1], p[0]]; };
    var narrow = window.innerWidth <= 640;
    var map = L.map(el, { scrollWheelZoom: false, dragging: !touch, tap: false, zoomSnap: 0.25, attributionControl: true, zoomControl: false });
    map.attributionControl.setPrefix(false);
    // zoom buttons on every screen (bottom-left on phones, away from the compass corner)
    L.control.zoom({ position: narrow ? 'bottomleft' : 'topleft' }).addTo(map);
    // laptop: the plain mouse wheel keeps scrolling the page; Ctrl/⌘ + wheel and trackpad pinch (sent as Ctrl + wheel) zoom the map
    var hint = document.createElement('div'); hint.className = 'rmap__hint'; hint.setAttribute('aria-hidden', 'true');
    hint.textContent = /Mac|iPhone|iPad/.test(navigator.platform) ? 'Use ⌘ + scroll to zoom the map' : 'Use Ctrl + scroll to zoom the map';
    el.appendChild(hint);
    var hintT;
    el.addEventListener('wheel', function (e) {
      if (e.ctrlKey || e.metaKey) {
        e.preventDefault();
        var step = Math.max(-1, Math.min(1, -e.deltaY / 60)) * 0.5;
        map.setZoomAround(map.mouseEventToContainerPoint(e), map.getZoom() + step, { animate: false });
      } else if (!touch) {
        hint.classList.add('is-on'); clearTimeout(hintT); hintT = setTimeout(function () { hint.classList.remove('is-on'); }, 1400);
      }
    }, { passive: false });
    // touch screens: one finger scrolls the page until you zoom in (pinch, double tap or +), then it moves the map
    var baseZoom = null;
    if (touch) map.on('zoomend', function () {
      if (baseZoom === null) return;
      if (map.getZoom() > baseZoom + 0.1) map.dragging.enable(); else map.dragging.disable();
    });
    L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
      maxZoom: 17, attribution: '&copy; <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap</a>'
    }).addTo(map);
    var all = [];
    data.legs.forEach(function (leg) {
      var pts = leg.path.map(ll); all = all.concat(pts);
      L.polyline(pts, { color: '#fff', weight: leg.kind === 'car' ? 9 : 7, opacity: .95, lineCap: 'round', lineJoin: 'round', interactive: false }).addTo(map);
      L.polyline(pts, leg.kind === 'car'
        ? { color: '#0e2a41', weight: 5, opacity: 1, lineCap: 'round', lineJoin: 'round', interactive: false }
        : leg.kind === 'walk' // on foot: navy dotted line (footsteps) along the real lanes
          ? { color: '#0e2a41', weight: 5, opacity: 1, dashArray: '0.1 9', lineCap: 'round', lineJoin: 'round', interactive: false }
          : { color: '#a5762a', weight: 4, opacity: 1, dashArray: '8 8', lineCap: 'round', interactive: false }).addTo(map);
    });
    data.stops.forEach(function (s) {
      if (narrow && s.hideM) return; // stops too close together on a phone: one pin speaks for both (nameM)
      var side = (narrow && s.sideM) || s.side || 'right';
      if ((narrow && s.pinM) || s.mini) { // phones: small icon pin, its name shows on tap (no permanent label on a small map)
        var mini = L.marker(ll(s.at), { icon: L.divIcon({ className: 'rmap-pin rmap-pin--mini', html: svg(s.icon), iconSize: [22, 22], iconAnchor: [11, 11] }), keyboard: false, title: s.name }).addTo(map);
        mini.bindTooltip('<b>' + (s.nameM || s.name) + '</b>', { direction: 'top', offset: [0, -12], className: 'rmap-tip rmap-tip--top' });
        all.push(ll(s.at));
        return;
      }
      var icon = L.divIcon({ className: 'rmap-pin' + (s.start ? ' rmap-pin--start' : ''), html: svg(s.icon), iconSize: [34, 34], iconAnchor: [17, 17] });
      var m = L.marker(ll(s.at), { icon: icon, keyboard: false, title: s.name }).addTo(map);
      m.bindTooltip('<b>' + ((narrow && s.nameM) || s.name) + '</b>' + (s.note ? '<small>' + s.note + '</small>' : ''), {
        permanent: true, direction: side, offset: { left: [-20, 0], right: [20, 0], top: [0, -18], bottom: [0, 18] }[side] || [20, 0], className: 'rmap-tip rmap-tip--' + side
      });
      all.push(ll(s.at));
    });
    // drive-time tag on the road: tries points along the first leg (preferred spot first) and keeps
    // the first one that touches no pin, label, compass or legend — so it never covers anything
    var hasChip = !!(data.legs[0] && data.chip); // a pin-only map (no road) has no drive-time tag
    var road = hasChip ? data.legs[0].path.map(ll) : [[0, 0]];
    var chip = !hasChip ? null : L.tooltip({ permanent: true, direction: 'center', className: 'rmap-chip', interactive: false }).setLatLng(road[0]).setContent((narrow && data.chip.textM) || data.chip.text).addTo(map);
    // position by real distance along the road (mountain bends have many more points than straight roads)
    var cum = [0]; for (var q = 1; q < road.length; q++) cum.push(cum[q - 1] + Math.hypot(road[q][0] - road[q - 1][0], road[q][1] - road[q - 1][1]));
    var pointAt = function (t) { var goal = cum[cum.length - 1] * Math.max(0, Math.min(1, t)); for (var q = 1; q < cum.length; q++) { if (cum[q] >= goal) { var f = (goal - cum[q - 1]) / ((cum[q] - cum[q - 1]) || 1); return [road[q - 1][0] + (road[q][0] - road[q - 1][0]) * f, road[q - 1][1] + (road[q][1] - road[q - 1][1]) * f]; } } return road[road.length - 1]; };
    var placeChip = function () {
      if (!hasChip) return;
      var el = chip.getElement(); if (!el) return;
      var tries = []; for (var k = 0.08; k <= 0.921; k += 0.04) tries.push(k);
      tries.sort(function (x, y) { return Math.abs(x - data.chip.at) - Math.abs(y - data.chip.at); });
      var box = fig.getBoundingClientRect(), others = [].slice.call(fig.querySelectorAll('.rmap-pin, .rmap-tip, .rmap-compass, .rmap__legend, .leaflet-control-zoom'));
      // on the road first; if every spot there is taken, just above/below the road, then a little further off it.
      // If nothing is fully free (tiny phone maps), keep the spot that covers the least of the pins and labels.
      var rects = others.map(function (o) { return o.getBoundingClientRect(); });
      var shifts = [[0, 0], [0, -26], [0, 26], [0, -44], [0, 44], [-56, -26], [56, -26], [-56, 26], [56, 26]];
      var best = null, bestCover = Infinity;
      for (var s = 0; s < shifts.length; s++) {
        chip.options.offset = L.point(shifts[s][0], shifts[s][1]);
        for (var i = 0; i < tries.length; i++) {
          chip.setLatLng(pointAt(tries[i]));
          var c = el.getBoundingClientRect();
          if (c.left < box.left + 4 || c.right > box.right - 4 || c.top < box.top + 4 || c.bottom > box.bottom - 4) continue;
          var cover = 0;
          rects.forEach(function (b) {
            var w = Math.min(c.right, b.right + 3) - Math.max(c.left, b.left - 3), h = Math.min(c.bottom, b.bottom + 3) - Math.max(c.top, b.top - 3);
            if (w > 0 && h > 0) cover += w * h;
          });
          if (!cover) return;
          if (cover < bestCover) { bestCover = cover; best = [s, i]; }
        }
      }
      if (best) { chip.options.offset = L.point(shifts[best[0]][0], shifts[best[0]][1]); chip.setLatLng(pointAt(tries[best[1]])); return; }
      chip.options.offset = L.point(0, 0);
      chip.setLatLng(pointAt(data.chip.at));
    };
    // compass: which way is north, east, south and west
    var Compass = L.Control.extend({ options: { position: narrow ? (data.compassM || 'topright') : 'topright' }, onAdd: function () {
      var d = L.DomUtil.create('div', 'rmap-compass');
      d.innerHTML = '<span class="rmap-compass__l rmap-compass__l--n">N</span><span class="rmap-compass__l rmap-compass__l--e">E</span><span class="rmap-compass__l rmap-compass__l--s">S</span><span class="rmap-compass__l rmap-compass__l--w">W</span>' + star();
      d.setAttribute('aria-hidden', 'true');
      return d;
    } });
    map.addControl(new Compass());
    L.control.scale({ imperial: false, position: 'bottomleft' }).addTo(map);
    var fit = function () { map.invalidateSize(); map.fitBounds(L.latLngBounds(all), narrow ? (data.padM ? { paddingTopLeft: [data.padM[0], data.padM[1]], paddingBottomRight: [data.padM[2], data.padM[3]] } : { paddingTopLeft: [24, 44], paddingBottomRight: [96, 24] }) : (data.pad ? { paddingTopLeft: [data.pad[0], data.pad[1]], paddingBottomRight: [data.pad[2], data.pad[3]] } : { paddingTopLeft: [70, 60], paddingBottomRight: [150, 50] })); baseZoom = map.getZoom(); if (touch) map.dragging.disable(); placeChip(); };
    map.on('zoomend', placeChip);
    fit();
    window.addEventListener('resize', function () { clearTimeout(fig._t); fig._t = setTimeout(fit, 200); });
  });
})();

/* Phone menu: sub-links (Tours by city, Experiences) fold under their main
   title and open/close with a chevron button. Built from the existing markup
   (indented links follow their parent link), so no page HTML has to change. */
(function () {
  var panel = document.querySelector('#mnav .mobile-nav__panel');
  if (!panel) return;
  var isSub = function (el) { return el && el.tagName === 'A' && /padding-left:\s*26px/.test(el.getAttribute('style') || ''); };
  var n = 0;
  Array.prototype.slice.call(panel.children).forEach(function (el) {
    if (el.tagName !== 'A' || isSub(el) || !isSub(el.nextElementSibling)) return;
    var id = 'mnav-sub-' + (++n);
    var sub = document.createElement('div');
    sub.className = 'mnav-sub'; sub.id = id; sub.hidden = true;
    while (isSub(el.nextElementSibling)) { var s2 = el.nextElementSibling; s2.removeAttribute('style'); sub.appendChild(s2); }
    var row = document.createElement('div');
    row.className = 'mnav-row';
    var btn = document.createElement('button');
    btn.type = 'button'; btn.className = 'mnav-toggle';
    btn.setAttribute('aria-expanded', 'false');
    btn.setAttribute('aria-controls', id);
    btn.setAttribute('aria-label', 'Show ' + el.textContent.trim() + ' links');
    btn.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>';
    el.parentNode.insertBefore(row, el);
    row.appendChild(el); row.appendChild(btn);
    row.parentNode.insertBefore(sub, row.nextSibling);
    btn.addEventListener('click', function () {
      var open = btn.getAttribute('aria-expanded') !== 'true';
      btn.setAttribute('aria-expanded', String(open));
      btn.setAttribute('aria-label', (open ? 'Hide ' : 'Show ') + el.textContent.trim() + ' links');
      sub.hidden = !open;
    });
  });
})();

/* Phone menu layout: logo + close on top, links in the middle,
   Book + WhatsApp side by side in a footer (runs after the groups are built). */
(function () {
  var panel = document.querySelector('#mnav .mobile-nav__panel');
  if (!panel || panel.querySelector('.mnav-links')) return;
  var close = panel.querySelector('.mobile-nav__close');
  var clear = panel.querySelector('div[style*="clear"]');
  if (clear) clear.remove();
  var top = document.createElement('div'); top.className = 'mnav-top';
  var logo = document.createElement('img');
  logo.src = '/assets/images/logo-white.png'; logo.alt = 'Morocco Tours Hub'; logo.height = 44;
  top.appendChild(logo);
  if (close) { close.setAttribute('aria-label', 'Close menu'); top.appendChild(close); }
  var links = document.createElement('nav'); links.className = 'mnav-links'; links.setAttribute('aria-label', 'Menu');
  var actions = document.createElement('div'); actions.className = 'mnav-actions';
  var btns = document.createElement('div'); btns.className = 'mnav-actions__btns';
  Array.prototype.slice.call(panel.children).forEach(function (el) {
    if (el.classList.contains('btn')) {
      el.removeAttribute('style');
      var wa = el.classList.contains('btn--wa');
      el.className = 'mnav-btn ' + (wa ? 'mnav-btn--wa' : 'mnav-btn--book');
      el.innerHTML = wa
        ? '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38a9.9 9.9 0 004.74 1.21h.01c5.46 0 9.91-4.45 9.91-9.91 0-2.65-1.03-5.14-2.9-7.01A9.82 9.82 0 0012.04 2zm4.53 11.99c-.25-.12-1.47-.72-1.69-.81-.23-.08-.39-.12-.56.12-.17.25-.64.81-.78.97-.14.17-.29.19-.54.06-.25-.12-1.050-.39-1.99-1.23-.74-.66-1.23-1.47-1.38-1.72-.14-.25-.02-.38.11-.51.11-.11.25-.29.37-.43.13-.15.17-.25.25-.42.08-.17.04-.31-.02-.43-.06-.12-.56-1.34-.76-1.84-.2-.48-.41-.42-.56-.43h-.48c-.17 0-.43.06-.66.31-.22.25-.86.85-.86 2.07 0 1.22.89 2.4 1.01 2.56.12.17 1.75 2.67 4.23 3.74.59.26 1.05.41 1.41.52.59.19 1.13.16 1.56.1.48-.07 1.47-.6 1.670-1.18.21-.58.21-1.07.14-1.18-.06-.1-.22-.16-.47-.28z"/></svg>WhatsApp'
        : '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3.5" y="5" width="17" height="15" rx="2"/><path d="M3.5 9.5h17M8 3v4M16 3v4"/></svg>Plan My Trip';
      btns.appendChild(el);
    } else links.appendChild(el);
  });
  var here = location.pathname.replace(/\/index\.html$/, '/');
  links.querySelectorAll('a').forEach(function (a) {
    var p = a.pathname.replace(/\/index\.html$/, '/');
    if (!a.hash && p === here) a.setAttribute('aria-current', 'page');
  });
  actions.appendChild(btns);
  var line = document.createElement('p'); line.className = 'mnav-actions__line';
  line.innerHTML = 'Open 24/7 · <a href="tel:+212621460083">+212 621 460 083</a>';
  actions.appendChild(line);
  panel.appendChild(top); panel.appendChild(links); panel.appendChild(actions);
})();

/* Section bar (nav.dtnav): highlight the section you are reading; on phones keep that link in view */
(function () {
  var nav = document.querySelector('.dtnav');
  if (!nav || !('IntersectionObserver' in window)) return;
  var row = nav.querySelector('.dtnav__in');
  var links = Array.prototype.slice.call(nav.querySelectorAll('a[href^="#"]'));
  var map = {};
  links.forEach(function (a) { var el = document.querySelector(a.getAttribute('href')); if (el) map[el.id] = a; });
  var visible = {};
  function setActive(a) {
    links.forEach(function (l) { l.classList.toggle('is-active', l === a); });
    if (a && row.scrollWidth > row.clientWidth) {
      var left = a.offsetLeft - (row.clientWidth - a.offsetWidth) / 2;
      row.scrollTo({ left: Math.max(0, left), behavior: 'smooth' });
    }
  }
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) { visible[e.target.id] = e.isIntersecting; });
    var current = null;
    links.forEach(function (a) { var id = a.getAttribute('href').slice(1); if (visible[id] && !current) current = a; });
    if (current && !current.classList.contains('is-active')) setActive(current);
  }, { rootMargin: '-140px 0px -55% 0px' });
  Object.keys(map).forEach(function (id) { io.observe(document.getElementById(id)); });
})();

/* Half day / full day switch (.rc-switch): without JS both programmes stay visible */
(function () {
  var box = document.querySelector('.rc-switch');
  if (!box) return;
  var btns = box.querySelectorAll('button[data-show]'), plans = document.querySelectorAll('.rc-plan');
  var sel = document.getElementById('dt-length');
  function show(k) {
    btns.forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-show') === k); });
    plans.forEach(function (p) { p.hidden = p.getAttribute('data-plan') !== k; });
    if (sel) sel.selectedIndex = k === 'full' ? 1 : 0;
  }
  btns.forEach(function (b) { b.addEventListener('click', function () { show(b.getAttribute('data-show')); }); });
  if (sel) sel.addEventListener('change', function () { show(sel.selectedIndex ? 'full' : 'half'); });
  box.hidden = false;
  show('half');
})();

// Floating jump bar (hub pages, day trips, city tour pages): hidden at the top, slides in under the header
// when the first linked section reaches the top and hides again after the last linked section ends.
(function () {
  var bars = document.querySelectorAll('nav.tbar--dt, nav.tbar--float, nav.cat-nav');
  Array.prototype.forEach.call(bars, function (bar) {
    var targets = Array.prototype.map.call(bar.querySelectorAll('a[href^="#"]'), function (a) {
      return document.getElementById(a.getAttribute('href').slice(1));
    }).filter(Boolean);
    if (!targets.length && bar.dataset.floatFor) { var ft = document.getElementById(bar.dataset.floatFor); if (ft) targets.push(ft); } // bars without links: data-float-for = id of the section they belong to
    if (!targets.length) return;
    bar.classList.add('bar-float');
    bar.setAttribute('aria-hidden', 'true');
    var on = false, queued = false;
    function set(v) {
      if (v === on) return;
      on = v;
      bar.classList.toggle('is-in', v);
      bar.setAttribute('aria-hidden', v ? 'false' : 'true');
    }
    function check() {
      queued = false;
      var top = Infinity, bottom = -Infinity;
      targets.forEach(function (t) { var r = t.getBoundingClientRect(); if (!r.height) return; top = Math.min(top, r.top); bottom = Math.max(bottom, r.bottom); });
      set(top <= 180 && bottom > 180);
    }
    function req() { if (!queued) { queued = true; requestAnimationFrame(check); } }
    window.addEventListener('scroll', req, { passive: true });
    window.addEventListener('resize', req);
    check();
  });
})();

/* phones: inner-page hero + the trust strip under it together fill the first screen (sets --hero-strip = strip height) */
(function () {
  var hero = document.querySelector('main > .page-hero:first-child');
  var strip = hero && hero.nextElementSibling;
  if (!strip || !strip.classList.contains('trust--lift')) return;
  function set() {
    var phone = window.matchMedia('(max-width: 640px)').matches;
    hero.style.setProperty('--hero-strip', phone ? strip.offsetHeight + 'px' : '0px');
  }
  set();
  window.addEventListener('resize', set);
  window.addEventListener('load', set);
})();
