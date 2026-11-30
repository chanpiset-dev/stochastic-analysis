'use strict';

(() => {
    const figure = document.getElementById('ch17-drift');
    const drift = figure.querySelector('#ch17-rate');
    const time = figure.querySelector('#ch17-time');
    const svg = figure.querySelector(':scope > svg');
    const reading = figure.querySelector('[data-reading]');
    const x = value => 44 + (value + 5) * 34;
    const y = density => 196 - 177 * density;
    const normalDensity = (value, mean, variance) =>
        Math.exp(-((value - mean) ** 2) / (2 * variance)) / Math.sqrt(2 * Math.PI * variance);
    const axis = (x1, y1, x2, y2) => node('line', {x1, y1, x2, y2, stroke: muted});
    const label = (px, py, text) => node('text',
        {x: px, y: py, fill: '#26343d', 'text-anchor': 'middle', 'font-size': 14}, text);

    function curve(mean, t, color) {
        const points = Array.from({length: 161}, (_, j) => {
            const z = -5 + j / 16;
            return [x(z), y(normalDensity(z, mean, t))].join(',');
        });
        return node('polyline', {points: points.join(' '), fill: 'none', stroke: color, 'stroke-width': 2});
    }

    function draw() {
        const a = Number(drift.value);
        const t = Number(time.value) / 4;
        const mean = a * t;
        const pieces = [
            axis(x(-5), y(0), x(5), y(0)), axis(x(-5), y(0), x(-5), y(0.8)),
            label(220, 24, 'Endpoint probability densities'),
            ...[0, 0.4, 0.8].map(density => label(22, y(density) + 4, String(density))),
            ...[-4, -2, 0, 2, 4].map(z => label(x(z), 217, String(z))),
            label(217, 240, 'Endpoint')
        ];
        if (t === 0) {
            pieces.push(node('circle', {cx: x(0), cy: y(0), r: 5, fill: blue}),
                label(x(0), 87, 'Both laws are a point mass at zero'));
        } else {
            pieces.push(curve(0, t, blue), curve(mean, t, orange));
        }
        svg.replaceChildren(...pieces);
        figure.querySelector('output[for="ch17-rate"]').textContent = a.toFixed(2);
        figure.querySelector('output[for="ch17-time"]').textContent = t.toFixed(2);
        reading.dataset.mean = mean;
        reading.dataset.variance = t;
        reading.dataset.atZero = Math.exp(-a * a * t / 2);
        reading.textContent = 'Tilted mean: ' + mean.toFixed(4) + ' · Variance: ' + t.toFixed(4) +
            ' · Exact mean likelihood: 1';
    }

    bindFigurePlayback(figure, time, draw, {stepsPerTick: 1, interval: 650});
    drift.addEventListener('input', draw);
    draw();
})();
