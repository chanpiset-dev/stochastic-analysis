'use strict';

(() => {
    const figure = document.getElementById('ch11-occupation');
    const band = document.getElementById('ch11-band');
    const horizon = document.getElementById('ch11-horizon');
    const svg = figure.querySelector(':scope > svg');
    const ink = '#26343d';
    const random = rng(118);
    const gridCount = 256;
    const path = [0];
    for (let k = 1; k <= gridCount; k += 1) {
        path.push(path[k - 1] + normal(random) / Math.sqrt(gridCount));
    }
    const limit = Math.max(2, Math.ceil(Math.max(...path.map(Math.abs))));
    const x = t => 44 + 347 * t;
    const y = value => 120 - 78 * value / limit;

    function label(px, py, text, anchor = 'middle') {
        return node('text', {x: px, y: py, fill: ink, 'font-size': 14, 'text-anchor': anchor}, text);
    }
    function line(x1, y1, x2, y2, stroke, extra = {}) {
        return node('line', {x1, y1, x2, y2, stroke, ...extra});
    }

    function expectedOccupation(a, t) {
        if (t === 0) return 0;
        const z = a / Math.sqrt(t);
        const twiceTail = twiceStandardNormalTail(z);
        const density = Math.exp(-(z ** 2) / 2) / Math.sqrt(2 * Math.PI);
        return t * (1 - twiceTail) + 2 * a * Math.sqrt(t) * density - a ** 2 * twiceTail;
    }

    function draw() {
        const a = Number(band.value) / 4;
        const t = Number(horizon.value) / 4;
        const n = t * gridCount;
        const expected = expectedOccupation(a, t);
        svg.replaceChildren(
            node('rect', {x: x(0), y: y(a), width: x(1) - x(0), height: y(-a) - y(a), fill: orange, opacity: 0.14}),
            line(x(0), y(0), x(1), y(0), muted),
            line(x(0), y(-limit), x(0), y(limit), muted),
            label(x(0), 24, 'Brownian position', 'start'),
            label(x(0) - 8, y(limit) + 5, String(limit), 'end'),
            label(x(0) - 8, y(0) + 5, '0', 'end'),
            label(x(0) - 8, y(-limit) + 5, String(-limit), 'end'),
            label(x(0), 219, '0'),
            label(x(0.5), 219, '0.5'),
            label(x(1), 219, '1'),
            label(x(0.5), 240, 'Time')
        );
        let occupied = 0;
        for (let k = 0; k < n; k += 1) {
            const inside = Math.abs(path[k]) < a;
            occupied += Number(inside);
            svg.append(line(x(k / gridCount), y(path[k]), x((k + 1) / gridCount), y(path[k + 1]),
                inside ? blue : muted, {'data-counted': String(inside), 'stroke-width': 2}));
        }
        svg.append(node('circle', {cx: x(t), cy: y(path[n]), r: 4, fill: blue}));
        figure.querySelector('output[for="ch11-band"]').textContent = a.toFixed(2);
        figure.querySelector('output[for="ch11-horizon"]').textContent = t.toFixed(2);
        const reading = figure.querySelector('[data-reading]');
        reading.dataset.expected = expected;
        const observed = occupied / gridCount;
        reading.dataset.observed = observed;
        reading.textContent = 'Expected occupation: ' + expected.toFixed(6) +
            ' · Seeded grid estimate: ' + observed.toFixed(6) +
            ' · Grid occupation per unit width: ' + (observed / (2 * a)).toFixed(6);
    }
    band.addEventListener('input', draw);
    bindFigurePlayback(figure, horizon, draw, {stepsPerTick: 1, interval: 650});
    draw();
})();
