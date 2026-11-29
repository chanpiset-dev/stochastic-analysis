'use strict';

(() => {
    const figure = document.getElementById('ch10-first-passage');
    const barrier = document.getElementById('ch10-level');
    const horizon = document.getElementById('ch10-time');
    const svg = figure.querySelector(':scope > svg');
    const x = t => 48 + 344 * t / 4;
    const y = p => 191 - 146 * p;
    const ink = '#26343d';

    function reflectedProbability(level, time) {
        if (time === 0) return 0;
        const start = level / Math.sqrt(time);
        if (start >= 10) return 0;
        // Simpson integration of twice the standard normal upper tail.
        const count = 512;
        const step = (10 - start) / count;
        const integrand = z => Math.exp(-(z ** 2) / 2);
        let sum = integrand(start) + integrand(10);
        for (let i = 1; i < count; i += 1) {
            sum += (i % 2 ? 4 : 2) * integrand(start + i * step);
        }
        return Math.sqrt(2 / Math.PI) * step * sum / 3;
    }

    function label(px, py, text, anchor = 'middle') {
        return node('text', {x: px, y: py, fill: ink, 'font-size': 14, 'text-anchor': anchor}, text);
    }
    function line(x1, y1, x2, y2, stroke, extra = {}) {
        return node('line', {x1, y1, x2, y2, stroke, ...extra});
    }

    function draw() {
        const a = Number(barrier.value) / 2;
        const t = Number(horizon.value) / 20;
        const p = reflectedProbability(a, t);
        const points = Array.from({length: 161}, (_, i) => {
            const time = i / 40;
            return [x(time), y(reflectedProbability(a, time))].join(',');
        });
        svg.replaceChildren(
            line(x(0), y(0), x(4), y(0), ink),
            line(x(0), y(0), x(0), y(1), ink),
            label(x(0), 25, 'Probability of first passage by time', 'start'),
            label(x(0) - 7, y(1) + 4, '1', 'end'),
            label(x(0) - 7, y(0.5) + 4, '0.5', 'end'),
            label(x(0) - 7, y(0) + 4, '0', 'end'),
            label(x(0), 211, '0'),
            label(x(2), 211, '2'),
            label(x(4), 211, '4'),
            label(x(2), 234, 'Elapsed time'),
            node('polyline', {points: points.join(' '), stroke: blue, fill: 'none', 'stroke-width': 2.5}),
            line(x(t), y(0), x(t), y(p), orange, {'stroke-dasharray': '5 4'}),
            node('circle', {cx: x(t), cy: y(p), r: 4, fill: orange})
        );
        figure.querySelector('output[for="ch10-level"]').textContent = a.toFixed(1);
        figure.querySelector('output[for="ch10-time"]').textContent = t.toFixed(2);
        const reading = figure.querySelector('[data-reading]');
        reading.dataset.probability = p;
        reading.textContent = 'First-passage probability: ' + p.toFixed(6);
    }
    barrier.addEventListener('input', draw);
    horizon.addEventListener('input', draw);
    draw();
})();
