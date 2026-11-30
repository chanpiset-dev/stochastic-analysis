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
        return time === 0 ? 0 : twiceStandardNormalTail(level / Math.sqrt(time));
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
        const display = p === 0 && t > 0 ? '< 2e-23' :
            p > 0 && p < 1e-6 ? p.toExponential(3) : p.toFixed(6);
        reading.textContent = 'First-passage probability: ' + display;
    }
    barrier.addEventListener('input', draw);
    bindFigurePlayback(figure, horizon, draw, {stepsPerTick: 2, interval: 100});
    draw();
})();
