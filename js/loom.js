/* A small loom. It turns text or a motif into cloth, thread by thread. */
(function () {
  'use strict';

  var DYE = {
    indigo: '#23307a', cotton: '#f7f4ea', alta: '#be1a3c',
    turmeric: '#f2b01e', leaf: '#1f7a57', leaf2: '#7fc29b'
  };

  // Each motif is a draft: # means the coloured weft passes over the warp.
  var MOTIFS = {
    chip: ['..#.#.#.#..', '..#.#.#.#..', '###########', '..#.....#..', '###.###.###', '..#.###.#..', '###.###.###', '..#.....#..', '###########', '..#.#.#.#..', '..#.#.#.#..'],
    car: ['...######....', '..#..#..##...', '.##..#...##..', '#############', '#############', '#############', '..###...###..', '...#.....#...'],
    drop: ['....#....', '....#....', '...###...', '...###...', '..#####..', '.#######.', '.#######.', '#########', '#########', '#########', '.#######.', '..#####..'],
    leaf: ['.......####', '....#######', '...####.###', '..####.###.', '.####.####.', '.###.####..', '.##.####...', '.#.####....', '.#####.....', '#..........'],
    robot: ['.....#.....', '.....#.....', '..#######..', '..#.###.#..', '..#######..', '....###....', '###########', '#.#######.#', '#.#######.#', '..#######..', '..##...##..', '..##...##..'],
    shuttle: ['....#######....', '..###########..', '####.......####', '###.#######.###', '####.......####', '..###########..', '....#######....'],
    heart: ['..##...##..', '.####.####.', '###########', '###########', '###########', '.#########.', '..#######..', '...#####...', '....###....', '.....#.....'],
    code: ['...#.....#...', '..#...#...#..', '.#....#....#.', '#....#......#', '#....#......#', '.#..#......#.', '..#.#.....#..', '...#.....#...'],
    bag: ['...#####...', '..#.....#..', '..#.....#..', '###########', '###########', '####...####', '###..#..###', '###.....###', '###########', '###########'],
    book: ['.####.####.', '#....#....#', '#.##.#.##.#', '#....#....#', '#.##.#.##.#', '#....#....#', '#.##.#.##.#', '#....#....#', '.####.####.', '.....#.....'],
    tree: ['.....#.....', '....###....', '...#####...', '..#######..', '....###....', '...#####...', '..#######..', '.#########.', '###########', '.....#.....', '.....#.....'],
    buti: ['...#...', '..#.#..', '.#.#.#.', '#.###.#', '.#.#.#.', '..#.#..', '...#...']
  };

  function shade(hex, amount) {
    var n = parseInt(hex.slice(1), 16), out = '#';
    [16, 8, 0].forEach(function (s) {
      var v = Math.max(0, Math.min(255, ((n >> s) & 255) + amount));
      out += ('0' + v.toString(16)).slice(-2);
    });
    return out;
  }

  function grid(cols, rows) {
    var g = [];
    for (var r = 0; r < rows; r++) g.push(new Uint8Array(cols));
    return g;
  }

  function stamp(g, motif, x, y, value) {
    motif.forEach(function (line, r) {
      for (var c = 0; c < line.length; c++) {
        if (line[c] === '#' && g[y + r] && x + c >= 0 && x + c < g[0].length) g[y + r][x + c] = value;
      }
    });
  }

  // Sari border: solid lines with a row of temple points
  function border(g, value, second) {
    var rows = g.length, cols = g[0].length;
    for (var c = 0; c < cols; c++) {
      g[1][c] = g[rows - 2][c] = value;
      g[2][c] = g[rows - 3][c] = value;
      var t = c % 8, h = t < 4 ? t : 8 - t;
      for (var k = 0; k < h; k++) {
        g[4 + k][c] = second;
        g[rows - 5 - k][c] = second;
      }
    }
  }

  function setup(canvas, w, h) {
    var dpr = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = Math.round(w * dpr);
    canvas.height = Math.round(h * dpr);
    var ctx = canvas.getContext('2d');
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, w, h);
    return ctx;
  }

  function warp(ctx, cols, p, top, bottom, color) {
    for (var c = 0; c < cols; c++) {
      ctx.fillStyle = c % 2 ? shade(color, 8) : color;
      ctx.fillRect(c * p + p * 0.18, top, p * 0.64, bottom - top);
    }
  }

  function cell(ctx, c, r, p, top, v, colors) {
    var x = c * p, y = top + r * p, base = colors[0];
    if (v) {
      var col = colors[v];
      ctx.fillStyle = col;
      ctx.fillRect(x, y + p * 0.08, p + 0.5, p * 0.84);
      ctx.fillStyle = shade(col, -26);
      ctx.fillRect(x, y + p * 0.76, p + 0.5, p * 0.16);
      ctx.fillStyle = shade(col, 20);
      ctx.fillRect(x + p * 0.12, y + p * 0.16, p * 0.7, p * 0.16);
    } else if ((c + r) % 2) {
      ctx.fillStyle = shade(base, 16);
      ctx.fillRect(x, y + p * 0.1, p + 0.5, p * 0.8);
      ctx.fillStyle = shade(base, -8);
      ctx.fillRect(x, y + p * 0.74, p + 0.5, p * 0.16);
    } else {
      ctx.fillStyle = shade(base, -14);
      ctx.fillRect(x, y, p + 0.5, p + 0.5);
      ctx.fillStyle = shade(base, 4);
      ctx.fillRect(x + p * 0.12, y, p * 0.76, p + 0.5);
    }
  }

  function swatch(canvas) {
    var w = canvas.clientWidth, h = canvas.clientHeight;
    if (!w || !h) return;
    var p = Number(canvas.dataset.pitch) || 5, fringe = 14;
    var cols = Math.ceil(w / p), rows = Math.floor((h - fringe) / p);
    var ctx = setup(canvas, w, h), g = grid(cols, rows);
    var ground = DYE[canvas.dataset.ground], thread = DYE[canvas.dataset.thread];
    var m = MOTIFS[canvas.dataset.motif] || MOTIFS.buti, mw = m[0].length, mh = m.length;
    var gapX = mw + 7, gapY = mh + 6, inner = rows - 18;
    var lines = Math.max(1, Math.floor((inner + 6) / gapY));
    var y0 = 9 + Math.max(0, Math.round((inner - (lines * gapY - 6)) / 2));
    for (var l = 0; l < lines; l++) {
      var shift = l % 2 ? Math.round(gapX / 2) : 0;
      var count = Math.ceil(cols / gapX) + 1, start = Math.round((cols - (count * gapX - 7)) / 2) + shift - (l % 2 ? gapX : 0);
      for (var i = 0; i <= count; i++) stamp(g, m, start + i * gapX, y0 + l * gapY, 1);
    }
    border(g, 1, 1);
    warp(ctx, cols, p, 0, h, shade(ground, ground === DYE.cotton ? -34 : 10));
    for (var r = 0; r < rows; r++) for (var c = 0; c < cols; c++) cell(ctx, c, r, p, 0, g[r][c], [ground, thread]);
  }

  function draft(text, cols, rows) {
    var g = grid(cols, rows), top = 10, room = rows - 20;
    border(g, 2, 3);
    var o = document.createElement('canvas');
    o.width = cols; o.height = room;
    var x = o.getContext('2d', { willReadFrequently: true });
    var size = room * 1.24, face = /^[\u0987\u09ae\u09a8\sA-Za-z]*$/.test(text) ? '"Anek Emon"' : '"Anek Bangla"';
    var font = function () { return '800 ' + size + 'px "Anek", ' + face + ', sans-serif'; };
    x.font = font();
    var tw = x.measureText(text).width, max = cols - 10;
    if (tw > max) { size *= max / tw; x.font = font(); tw = x.measureText(text).width; }
    var m = x.measureText(text), hgt = m.actualBoundingBoxAscent + m.actualBoundingBoxDescent;
    if (hgt > room) { size *= room / hgt; x.font = font(); m = x.measureText(text); tw = m.width; hgt = m.actualBoundingBoxAscent + m.actualBoundingBoxDescent; }
    var left = Math.round((cols - tw) / 2);
    x.fillStyle = '#fff';
    x.fillText(text, left, Math.round((room - hgt) / 2 + m.actualBoundingBoxAscent));
    var d = x.getImageData(0, 0, cols, room).data;
    for (var r = 0; r < room; r++) for (var c = 0; c < cols; c++) if (d[(r * cols + c) * 4 + 3] > 118) g[top + r][c] = 1;
    // Small buti flowers fill the ground on both sides of the name
    var b = MOTIFS.buti, ends = [left - 5, Math.round(left + tw) + 5];
    for (var row = 0, y = top + 1; y + 7 <= top + room; y += 10, row++) {
      for (var k = 0; k < cols; k += 14) {
        var bx = k + (row % 2 ? 7 : 0);
        if (bx + 7 < ends[0] || bx > ends[1]) stamp(g, b, bx, y, 4);
      }
    }
    return g;
  }

  function weave(canvas, text, animate) {
    var w = canvas.clientWidth, h = canvas.clientHeight, p = w < 700 ? 4 : 6;
    var fringe = 18, cols = Math.ceil(w / p), rows = Math.floor((h - fringe) / p);
    var ctx = setup(canvas, w, h), g = draft(text, cols, rows);
    var colors = [DYE.indigo, DYE.cotton, DYE.alta, DYE.turmeric, '#8f9be0'];
    var token = (canvas._token = (canvas._token || 0) + 1);
    warp(ctx, cols, p, 0, h, '#46539f');
    function line(r) { for (var c = 0; c < cols; c++) cell(ctx, c, r, p, 0, g[r][c], colors); }
    if (!animate) { for (var r = 0; r < rows; r++) line(r); return; }
    var start = null, done = 0, time = 2200;
    function frame(t) {
      if (canvas._token !== token) return;
      if (start === null) start = t;
      var at = Math.min(rows, (t - start) / time * rows);
      while (done < Math.floor(at)) line(done++);
      if (done < rows) {
        // The shuttle: one pick crossing the open warp, left then right
        var part = at - done, n = Math.floor(part * cols), odd = done % 2;
        for (var i = 0; i < n; i++) { var c = odd ? cols - 1 - i : i; cell(ctx, c, done, p, 0, g[done][c], colors); }
        window.requestAnimationFrame(frame);
      }
    }
    window.requestAnimationFrame(frame);
  }

  window.Loom = { swatch: swatch, weave: weave };
})();
