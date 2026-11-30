'use strict';

(() => {
    const figure = document.getElementById('d-mode');
    const index = document.getElementById('d-mode-index');
    const time = document.getElementById('d-mode-time');
    const svg = figure.querySelector('svg');
    const ink = '#26343d';
    const x = position => 48 + 334 * position;
    const y = value => 125 - 79 * value;

    function label(px, py, text, anchor = 'middle') {
        return node('text', {x: px, y: py, 'text-anchor': anchor, 'font-size': 14, fill: ink}, text);
    }

    function curve(n, amplitude, color, dashes) {
        const points = Array.from({length: 161}, (_, i) => {
            const position = i / 160;
            const value = i === 0 || i === 160 ? 0 : amplitude * Math.sin(n * Math.PI * position);
            return [x(position), y(value)].join(',');
        });
        return node('polyline', {
            points: points.join(' '), stroke: color, 'stroke-dasharray': dashes,
            fill: 'none', 'stroke-width': 2, 'data-amplitude': amplitude
        });
    }

    function draw() {
        const n = Number(index.value);
        const t = Number(time.value);
        const amplitude = Math.exp(-(n ** 2) * t);
        const energy = amplitude ** 2 / 2;
        figure.querySelector('output[for="d-mode-index"]').textContent = n;
        figure.querySelector('output[for="d-mode-time"]').textContent = t.toFixed(2);
        const reading = figure.querySelector('[data-reading]');
        reading.textContent = 'Amplitude: ' + amplitude.toPrecision(6) +
            ' · Squared integral: ' + energy.toPrecision(6);
        reading.dataset.energy = energy;
        svg.replaceChildren(
            node('line', {x1: x(0), y1: y(0), x2: x(1), y2: y(0), stroke: muted}),
            node('line', {x1: x(0), y1: y(-1), x2: x(0), y2: y(1), stroke: muted}),
            label(x(0), 25, 'Temperature relative to baseline', 'start'),
            label(x(0) - 7, y(1) + 5, '1', 'end'),
            label(x(0) - 7, y(0) + 5, '0', 'end'),
            label(x(0) - 7, y(-1) + 5, '−1', 'end'),
            label(x(0), 222, '0'),
            label(x(0.5), 222, '1/2'),
            label(x(1), 222, '1'),
            label(x(0.5), 244, 'Position'),
            curve(n, 1, muted, '6 4'), curve(n, amplitude, blue, 'none')
        );
    }

    index.addEventListener('input', draw);
    bindFigurePlayback(figure, time, draw, {interval: 200});
    draw();
})();
