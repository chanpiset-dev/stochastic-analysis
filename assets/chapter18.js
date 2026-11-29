'use strict';

(() => {
    const figure = document.getElementById('ch18-semigroup');
    const first = figure.querySelector('#ch18-first');
    const second = figure.querySelector('#ch18-second');
    const svg = figure.querySelector(':scope > svg');
    const reading = figure.querySelector('[data-reading]');
    const initialVariance = 0.25;
    const x = z => 219 + 42 * z;
    const y = value => 198 - 144 * value;
    const profile = (z, variance) => Math.sqrt(initialVariance / variance) * Math.exp(-z * z / (2 * variance));
    const axis = (x1, y1, x2, y2) => node('line', {x1, y1, x2, y2, stroke: muted});
    const label = (px, py, text) => node('text',
        {x: px, y: py, fill: '#26343d', 'font-size': 14, 'text-anchor': 'middle'}, text);
    function curve(variance, color, dash = '') {
        const points = Array.from({length: 129}, (_, j) => {
            const z = (j - 64) / 16;
            return [x(z), y(profile(z, variance))].join(',');
        }).join(' ');
        return node('polyline', {points, fill: 'none', stroke: color, 'stroke-width': 2, 'stroke-dasharray': dash});
    }

    function draw() {
        const s = Number(first.value) / 4;
        const t = Number(second.value) / 4;
        const variance = initialVariance + s + t;
        svg.replaceChildren(
            axis(x(-4), y(0), x(4), y(0)), axis(x(0), y(0), x(0), y(1)),
            label(219, 24, 'One-step and two-step evolution'),
            ...[-4, -2, 0, 2, 4].map(z => label(x(z), 219, String(z))),
            label(219, 240, 'Position'),
            curve(initialVariance, muted), curve(initialVariance + s, blue),
            curve(variance, orange), curve(initialVariance + (s + t), '#26343d', '3 5')
        );
        figure.querySelector('output[for="ch18-first"]').textContent = s.toFixed(2);
        figure.querySelector('output[for="ch18-second"]').textContent = t.toFixed(2);
        reading.dataset.variance = variance;
        reading.dataset.peak = profile(0, variance);
        reading.dataset.atOne = profile(1, variance);
        reading.textContent = 'Final variance: ' + variance.toFixed(2) +
            ' · Final peak: ' + profile(0, variance).toFixed(4);
    }

    first.addEventListener('input', draw);
    second.addEventListener('input', draw);
    draw();
})();
