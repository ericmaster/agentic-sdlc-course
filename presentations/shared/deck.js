window.addEventListener('DOMContentLoaded', function () {
  var impressEl = document.getElementById('impress');
  var reduceQuery = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)');
  var storedMotion = null;
  try { storedMotion = sessionStorage.getItem('deck-reduced-motion'); } catch (e) {}
  var reducedMotion = storedMotion === '1' || (storedMotion === null && reduceQuery && reduceQuery.matches);

  function applyMotionPreference(isReduced) {
    reducedMotion = !!isReduced;
    document.body.classList.toggle('reduced-motion', reducedMotion);
    if (impressEl) {
      impressEl.setAttribute('data-transition-duration', reducedMotion ? '0' : '750');
    }
    var btn = document.getElementById('hud-motion');
    if (btn) {
      btn.setAttribute('aria-pressed', reducedMotion ? 'true' : 'false');
      btn.textContent = reducedMotion ? 'Plano' : '3D';
      btn.title = reducedMotion ? 'Activar transiciones 3D' : 'Reducir movimiento (modo plano)';
    }
    try { sessionStorage.setItem('deck-reduced-motion', reducedMotion ? '1' : '0'); } catch (e) {}
  }

  applyMotionPreference(reducedMotion);

  var api = impress();
  api.init();

  // Move shared world-canvas SVG into impress.js transformed .canvas layer so it pans/zooms 1:1 with steps
  var worldSvg = document.getElementById('world-canvas');
  if (worldSvg && impressEl) {
    var innerCanvas = impressEl.firstElementChild;
    if (innerCanvas && innerCanvas !== worldSvg && !innerCanvas.classList.contains('step')) {
      innerCanvas.insertBefore(worldSvg, innerCanvas.firstChild);
    }
  }

  var steps = Array.from(document.querySelectorAll('#impress .step:not(.overview-step)'));
  var dots = Array.from(document.querySelectorAll('.hud-dot'));
  var edges = Array.from(document.querySelectorAll('.world-edge-live'));
  var counter = document.getElementById('hud-counter');
  var liveRegion = document.getElementById('hud-live');

  function updateState(activeEl) {
    var isOverview = activeEl && activeEl.id === 'overview';
    var idx = isOverview ? steps.length : steps.indexOf(activeEl);

    if (counter) {
      if (isOverview) {
        counter.textContent = 'Mapa';
      } else if (idx >= 0) {
        var cur = String(idx + 1).padStart(2, '0');
        var tot = String(steps.length).padStart(2, '0');
        counter.textContent = cur + ' / ' + tot;
      }
    }

    // WCAG 2.2 AA: mark inactive steps inert so keyboard focus never wanders off-screen
    steps.forEach(function (el, i) {
      var inactive = !isOverview && el !== activeEl;
      if ('inert' in el) el.inert = inactive;
      if (dots[i]) {
        dots[i].classList.toggle('is-past', isOverview || (idx >= 0 && i < idx));
        dots[i].classList.toggle('is-active', !isOverview && i === idx);
        dots[i].setAttribute('aria-current', (!isOverview && i === idx) ? 'step' : 'false');
      }
    });

    // Animate shared world-canvas edges
    edges.forEach(function (edge) {
      var toIdx = Number(edge.getAttribute('data-to'));
      edge.classList.toggle('is-reached', isOverview || (idx >= 0 && toIdx <= idx));
    });

    // Announce current slide title to screen readers
    if (liveRegion && activeEl) {
      var heading = activeEl.querySelector('h1, h2');
      liveRegion.textContent = isOverview
        ? 'Vista mapa general'
        : (heading ? ('Diapositiva ' + (idx + 1) + ': ' + heading.textContent.trim()) : ('Diapositiva ' + (idx + 1)));
    }
  }

  document.addEventListener('impress:stepenter', function (e) {
    updateState(e.target);
  });

  // Allow clicking any slide directly from the overview map
  steps.forEach(function (el) {
    el.addEventListener('click', function () {
      if (document.body.classList.contains('impress-on-overview')) {
        api.goto(el.id);
      }
    });
  });

  dots.forEach(function (dot) {
    dot.addEventListener('click', function () {
      var targetId = dot.getAttribute('data-target');
      if (targetId) api.goto(targetId);
    });
  });

  var prevBtn = document.getElementById('hud-prev');
  var nextBtn = document.getElementById('hud-next');
  var overBtn = document.getElementById('hud-overview');
  var motionBtn = document.getElementById('hud-motion');

  if (prevBtn) prevBtn.addEventListener('click', function () { api.prev(); });
  if (nextBtn) nextBtn.addEventListener('click', function () { api.next(); });
  if (overBtn) overBtn.addEventListener('click', function () { api.goto('overview'); });
  if (motionBtn) motionBtn.addEventListener('click', function () { applyMotionPreference(!reducedMotion); });

  document.addEventListener('keydown', function (e) {
    var tag = e.target && e.target.tagName ? e.target.tagName.toLowerCase() : '';
    if (tag === 'input' || tag === 'textarea' || tag === 'select') return;
    if (e.key === 'o' || e.key === 'O') {
      api.goto('overview');
    }
  });

  var initial = document.querySelector('#impress .step.active') || steps[0];
  if (initial) updateState(initial);
});
