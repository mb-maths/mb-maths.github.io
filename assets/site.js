/* MBMaths — petits scripts du site (recherche, filtres, onglets, QCM) */
(function () {
  'use strict';
  var norm = function (s) { return (s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, ''); };

  /* Recherche de l'accueil */
  var input = document.getElementById('recherche');
  var results = document.getElementById('resultats');
  var indexEl = document.getElementById('index-recherche');
  if (input && results && indexEl) {
    var pages = JSON.parse(indexEl.textContent);
    var show = function () {
      var q = norm(input.value.trim());
      results.innerHTML = '';
      if (q.length < 2) { results.classList.remove('open'); return; }
      var words = q.split(/\s+/);
      var hits = pages.filter(function (p) {
        var hay = norm(p.t + ' ' + p.s + ' ' + (p.k || ''));
        return words.every(function (w) { return hay.indexOf(w) !== -1; });
      }).slice(0, 8);
      if (!hits.length) {
        var li = document.createElement('li');
        li.className = 'none';
        li.textContent = 'Rien trouvé. Essaie un autre mot.';
        results.appendChild(li);
      }
      hits.forEach(function (p) {
        var li = document.createElement('li');
        var a = document.createElement('a');
        a.href = p.u;
        var b = document.createElement('span'); b.textContent = p.t;
        var s = document.createElement('small'); s.textContent = p.s;
        a.appendChild(b); a.appendChild(s); li.appendChild(a); results.appendChild(li);
      });
      results.classList.add('open');
    };
    input.addEventListener('input', show);
    input.form && input.form.addEventListener('submit', function (e) {
      e.preventDefault();
      var first = results.querySelector('a');
      if (first) window.location.href = first.href;
    });
  }

  /* Filtre par thème (page niveau) */
  var chips = document.querySelectorAll('.chip[data-theme]');
  chips.forEach(function (chip) {
    chip.addEventListener('click', function () {
      var t = chip.getAttribute('data-theme');
      chips.forEach(function (c) { c.setAttribute('aria-pressed', c === chip ? 'true' : 'false'); });
      document.querySelectorAll('.card[data-theme]').forEach(function (card) {
        card.hidden = !(t === 'Tous' || card.getAttribute('data-theme') === t);
      });
    });
  });

  /* Onglets (boîte à outils) */
  var tabs = document.querySelectorAll('[role="tab"]');
  var openTab = function (id) {
    tabs.forEach(function (t) {
      var on = t.getAttribute('aria-controls') === id;
      t.setAttribute('aria-selected', on ? 'true' : 'false');
      document.getElementById(t.getAttribute('aria-controls')).hidden = !on;
    });
  };
  tabs.forEach(function (t) {
    t.addEventListener('click', function () {
      var id = t.getAttribute('aria-controls');
      openTab(id);
      history.replaceState(null, '', '#' + id);
    });
  });
  if (tabs.length && location.hash && document.getElementById(location.hash.slice(1))) openTab(location.hash.slice(1));

  /* Glossaire */
  var gloss = document.getElementById('glossaire-recherche');
  if (gloss) {
    gloss.addEventListener('input', function () {
      var q = norm(gloss.value.trim()), n = 0;
      document.querySelectorAll('.word').forEach(function (w) {
        var ok = !q || norm(w.textContent).indexOf(q) !== -1;
        w.hidden = !ok; if (ok) n++;
      });
      document.getElementById('glossaire-vide').hidden = n > 0;
    });
  }

  /* QCM : une question à la fois */
  var qcm = document.getElementById('qcm');
  var data = document.getElementById('qcm-data');
  if (qcm && data) {
    var Q = JSON.parse(data.textContent);
    var total = Q.length, step = 0, good = 0, answered = 0, timer = null;
    var score = qcm.querySelector('.qcm-score');
    var bar = qcm.querySelector('.bar div');
    var zone = qcm.querySelector('.qcm-zone');
    var render = function () {
      bar.style.width = Math.round(100 * answered / total) + '%';
      score.textContent = answered === 0 ? total + ' questions' : good + ' / ' + answered + ' bonne' + (good > 1 ? 's' : '') + ' réponse' + (good > 1 ? 's' : '');
      zone.innerHTML = '';
      if (step >= total) {
        var end = document.createElement('div');
        end.className = 'end';
        var txt = document.createElement('span');
        txt.textContent = good === total ? 'Parfait : ' + good + ' / ' + total + ' ! Tu maîtrises les bases.' : 'Score : ' + good + ' / ' + total + '. Revois le cours sur les questions ratées, puis recommence.';
        var again = document.createElement('button');
        again.type = 'button'; again.textContent = 'Recommencer';
        again.addEventListener('click', function () { step = 0; good = 0; answered = 0; render(); });
        end.appendChild(txt); end.appendChild(again); zone.appendChild(end);
        again.focus();
        return;
      }
      var q = Q[step];
      var num = document.createElement('span'); num.className = 'q-num'; num.textContent = 'Question ' + (step + 1) + ' / ' + total;
      var text = document.createElement('span'); text.className = 'q-text'; text.textContent = q[0];
      var opts = document.createElement('div'); opts.className = 'opts';
      var fb = document.createElement('span'); fb.className = 'fb'; fb.setAttribute('aria-live', 'polite');
      q[1].forEach(function (label, i) {
        var b = document.createElement('button');
        b.type = 'button'; b.className = 'opt'; b.textContent = label;
        b.addEventListener('click', function () {
          var buttons = opts.querySelectorAll('button');
          buttons.forEach(function (x) { x.disabled = true; });
          buttons[q[2]].classList.add('right'); buttons[q[2]].textContent = '✓ ' + q[1][q[2]];
          answered++;
          if (i === q[2]) { good++; fb.textContent = 'Bonne réponse !'; fb.classList.add('ok'); }
          else { b.classList.add('wrong'); b.textContent = '✗ ' + label; fb.textContent = 'Non : la bonne réponse est ' + q[1][q[2]]; fb.classList.add('ko'); }
          bar.style.width = Math.round(100 * answered / total) + '%';
          score.textContent = good + ' / ' + answered + ' bonne' + (good > 1 ? 's' : '') + ' réponse' + (good > 1 ? 's' : '');
          clearTimeout(timer);
          timer = setTimeout(function () { step++; render(); }, i === q[2] ? 900 : 2000);
        });
        opts.appendChild(b);
      });
      zone.appendChild(num); zone.appendChild(text); zone.appendChild(opts); zone.appendChild(fb);
    };
    render();
  }
})();
