// L'Allindiaor: modo oscuro, calendario de entradas y buscador.
(function () {
  var raiz = document.documentElement;

  // Modo claro / oscuro (se recuerda en el navegador).
  var boton = document.getElementById('cambiar-tema');
  if (boton) boton.addEventListener('click', function () {
    var oscuro = raiz.dataset.tema ? raiz.dataset.tema === 'oscuro'
      : matchMedia('(prefers-color-scheme: dark)').matches;
    raiz.dataset.tema = oscuro ? 'claro' : 'oscuro';
    try { localStorage.setItem('tema', raiz.dataset.tema); } catch (e) {}
  });

  var MESES = ['Enero', 'Febrero', 'Marzo', 'Abril', 'Mayo', 'Junio', 'Julio', 'Agosto',
    'Septiembre', 'Octubre', 'Noviembre', 'Diciembre'];

  function el(etiqueta, clase, texto) {
    var n = document.createElement(etiqueta);
    if (clase) n.className = clase;
    if (texto != null) n.textContent = texto;
    return n;
  }

  // Calendario: días con entradas enlazados.
  var cal = document.getElementById('calendario');
  if (cal) fetch('/entradas.json').then(function (r) { return r.json(); }).then(function (entradas) {
    var porDia = {};
    entradas.forEach(function (e) { (porDia[e.f] = porDia[e.f] || []).push(e); });
    var hoy = new Date();
    var ultima = entradas.length ? new Date(entradas[0].f + 'T12:00') : hoy;
    var ano = ultima.getFullYear(), mes = ultima.getMonth();

    function pintar() {
      cal.textContent = '';
      var cab = el('div', 'cal-cab');
      var ant = el('button', null, '‹'); ant.type = 'button'; ant.setAttribute('aria-label', 'Mes anterior');
      var sig = el('button', null, '›'); sig.type = 'button'; sig.setAttribute('aria-label', 'Mes siguiente');
      ant.onclick = function () { mes--; if (mes < 0) { mes = 11; ano--; } pintar(); };
      sig.onclick = function () { mes++; if (mes > 11) { mes = 0; ano++; } pintar(); };
      cab.append(ant, el('h2', null, MESES[mes] + ' ' + ano), sig);
      var rej = el('div', 'cal');
      ['L', 'M', 'X', 'J', 'V', 'S', 'D'].forEach(function (d) { rej.append(el('span', 'dia-sem', d)); });
      var hueco = (new Date(ano, mes, 1).getDay() + 6) % 7;
      for (var i = 0; i < hueco; i++) rej.append(el('span'));
      var dias = new Date(ano, mes + 1, 0).getDate();
      for (var d = 1; d <= dias; d++) {
        var clave = ano + '-' + String(mes + 1).padStart(2, '0') + '-' + String(d).padStart(2, '0');
        var lista = porDia[clave], celda;
        if (lista) {
          celda = el('a', 'dia', d); celda.href = lista[0].u;
          celda.title = lista.map(function (e) { return e.t; }).join(' · ');
        } else celda = el('span', 'dia', d);
        if (ano === hoy.getFullYear() && mes === hoy.getMonth() && d === hoy.getDate()) celda.className += ' hoy';
        rej.append(celda);
      }
      cal.append(cab, rej, el('p', 'cal-nota', 'Los días en azul tienen entradas.'));
    }
    pintar();
  }).catch(function () { cal.hidden = true; });

  // Buscador.
  var q = document.getElementById('q');
  if (q) {
    var res = document.getElementById('resultados'), indice = [];
    function norm(s) { return (s || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase(); }
    fetch('/indice-busqueda.json').then(function (r) { return r.json(); }).then(function (d) {
      indice = d; var p = new URLSearchParams(location.search).get('q'); if (p) { q.value = p; buscar(); }
    });
    function buscar() {
      var t = norm(q.value).split(/\s+/).filter(Boolean);
      res.textContent = '';
      if (!t.length) return;
      var hallados = indice.filter(function (e) {
        var texto = norm([e.t, e.r, e.e.join(' '), e.x].join(' '));
        return t.every(function (p) { return texto.indexOf(p) >= 0; });
      });
      if (!hallados.length) { res.append(el('p', 'noticia', 'No hay resultados.')); return; }
      hallados.slice(0, 40).forEach(function (e) {
        var a = el('a', 'noticia'); a.href = e.u;
        var tx = el('span', 'noticia-texto'); tx.append(el('strong', null, e.t));
        if (e.r) tx.append(el('span', 'tenue bloque-texto', e.r));
        a.append(el('span', 'noticia-fecha', e.f), tx);
        res.append(a);
      });
    }
    q.addEventListener('input', buscar);
  }
})();

// Filtro por sector en /infraestructuras/
(function () {
  var botones = document.querySelectorAll('.chip-filtro');
  if (!botones.length) return;
  botones.forEach(function (b) {
    b.addEventListener('click', function () {
      var s = b.getAttribute('data-sector');
      botones.forEach(function (x) { x.classList.toggle('activo', x === b); });
      document.querySelectorAll('.bloque-infra').forEach(function (bloque) {
        var visibles = 0;
        bloque.querySelectorAll('.reto').forEach(function (t) {
          var ok = !s || (' ' + t.getAttribute('data-sectores') + ' ').indexOf(' ' + s + ' ') >= 0;
          t.hidden = !ok; if (ok) visibles++;
        });
        bloque.hidden = !visibles;
      });
    });
  });
})();

// Cuenta atrás a la próxima revisión de noticias (horas de Madrid, de sitio.yaml).
(function () {
  var caja = document.getElementById('cuenta-atras');
  if (!caja || !window.Intl) return;
  var horas = caja.getAttribute('data-horas').split(' ').map(function (h) {
    var p = h.split(':'); return [+p[0], +p[1] || 0];
  });
  var reloj = caja.querySelector('.reloj'), nota = caja.querySelector('.cuenta-nota');
  var fmt = new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/Madrid', hourCycle: 'h23',
    year: 'numeric', month: 'numeric', day: 'numeric', hour: 'numeric', minute: 'numeric', second: 'numeric' });
  function partes(t) {
    var o = {}; fmt.formatToParts(new Date(t)).forEach(function (x) { o[x.type] = +x.value; }); return o;
  }
  // Desfase de Madrid respecto a UTC en el instante t (ms).
  function desfase(t) { var o = partes(t); return Date.UTC(o.year, o.month - 1, o.day, o.hour, o.minute, o.second) - Math.floor(t / 1000) * 1000; }
  // Instante UTC de una hora local de Madrid.
  function instante(a, m, d, h, mi) {
    var guess = Date.UTC(a, m - 1, d, h, mi);
    return guess - desfase(guess - desfase(guess));
  }
  function proxima(ahora) {
    var o = partes(ahora);
    for (var k = 0; k < 3; k++) {
      var dia = new Date(Date.UTC(o.year, o.month - 1, o.day + k));
      for (var i = 0; i < horas.length; i++) {
        var t = instante(dia.getUTCFullYear(), dia.getUTCMonth() + 1, dia.getUTCDate(), horas[i][0], horas[i][1]);
        if (t > ahora) return { t: t, manana: k > 0, h: horas[i] };
      }
    }
  }
  function dos(n) { return String(n).padStart(2, '0'); }
  var base = nota.textContent, sig;
  function pintar() {
    var ahora = Date.now();
    if (!sig || sig.t <= ahora) {
      sig = proxima(ahora);
      nota.textContent = (sig.manana ? 'Mañana' : 'Hoy') + ' a las ' + sig.h[0] + ':' + dos(sig.h[1]) + ' (hora de Madrid). ' + base.replace(' (hora de Madrid).', '.');
    }
    var s = Math.max(0, Math.round((sig.t - ahora) / 1000));
    reloj.innerHTML = '';
    [[Math.floor(s / 3600), 'h'], [Math.floor(s / 60) % 60, 'min'], [s % 60, 's']].forEach(function (p) {
      reloj.append(dos(p[0])); var u = document.createElement('small'); u.textContent = p[1]; reloj.append(u);
    });
    reloj.hidden = false;
  }
  pintar();
  setInterval(pintar, 1000);
})();
