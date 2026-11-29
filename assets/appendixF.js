'use strict';

(() => {
    const figure = document.getElementById('appf-arcsine');
    const threshold = figure.querySelector('#appf-threshold');
    const svg = figure.querySelector(':scope > svg');
    const reading = figure.querySelector('[data-reading]');
    const cdf = u => 2 * Math.asin(Math.sqrt(u)) / Math.PI;
    const x = u => 47 + 342 * u;
    const y = p => 199 - 153 * p;
    const axis = (x1, y1, x2, y2) => node('line', {x1, y1, x2, y2, stroke: muted});
    const text = (px, py, value) => node('text',
        {x: px, y: py, fill: '#26343d', 'text-anchor': 'middle', 'font-size': 14}, value);
    const curve = Array.from({length: 81}, (_, i) => {
        const angle = i * Math.PI / 160;
        return [x(Math.sin(angle) ** 2), y(i / 80)].join(',');
    }).join(' ');

    function draw() {
        const u = Number(threshold.value) / 100;
        const p = cdf(u);
        svg.replaceChildren(
            axis(x(0), y(0), x(1), y(0)), axis(x(0), y(0), x(0), y(1)),
            text(220, 23, 'Probability of occupation at or below threshold'),
            text(28, y(0) + 4, '0'), text(28, y(0.5) + 4, '0.5'), text(28, y(1) + 4, '1'),
            text(x(0), 220, '0'), text(x(0.5), 220, '0.5'), text(x(1), 220, '1'),
            text(218, 240, 'Fraction of time spent positive'),
            node('polyline', {points: curve, fill: 'none', stroke: blue, 'stroke-width': 2.5}),
            node('line', {x1: x(u), x2: x(u), y1: y(0), y2: y(p), stroke: orange, 'stroke-dasharray': '4 3'}),
            node('circle', {cx: x(u), cy: y(p), r: 4, fill: orange})
        );
        figure.querySelector('output[for="appf-threshold"]').textContent = u.toFixed(2);
        reading.dataset.probability = p;
        reading.textContent = 'Cumulative probability: ' + p.toFixed(4);
    }
    threshold.addEventListener('input', draw);
    draw();
})();
