window.addEventListener('DOMContentLoaded', function () {
  var api = impress();
  api.init();

  var steps = Array.from(document.querySelectorAll('#impress .step:not(.overview-step)'));
  var counter = document.getElementById('hud-counter');

  function updateCounter(el) {
    var idx = steps.indexOf(el);
    if (counter) {
      counter.textContent = idx >= 0 ? ('Slide ' + (idx + 1) + ' / ' + steps.length) : 'Mapa general';
    }
  }

  document.addEventListener('impress:stepenter', function (e) {
    updateCounter(e.target);
  });

  var prevBtn = document.getElementById('hud-prev');
  var nextBtn = document.getElementById('hud-next');
  var overBtn = document.getElementById('hud-overview');
  if (prevBtn) prevBtn.addEventListener('click', function () { api.prev(); });
  if (nextBtn) nextBtn.addEventListener('click', function () { api.next(); });
  if (overBtn) overBtn.addEventListener('click', function () { api.goto('overview'); });

  document.addEventListener('keydown', function (e) {
    if (e.key === 'o' || e.key === 'O') {
      api.goto('overview');
    }
  });
});
