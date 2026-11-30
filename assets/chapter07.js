'use strict';

(() => {
    const figure = document.getElementById('ch07-scaling');
    const steps = document.getElementById('ch07-steps');
    const time = document.getElementById('ch07-time');
    const svg = figure.querySelector(':scope > svg');
    const ink = '#26343d';
    const x = t => 48 + 346 * t;
    const y = value => 128 - 10 * value;
    const random = rng(701);
    const walk = [0];
    for (let k = 1; k <= 64; k += 1) {
        walk.push(walk[k - 1] + (random() < 0.5 ? -1 : 1));
    }

    function label(px, py, text, anchor = 'middle') {
        return node('text', {x: px, y: py, fill: ink, 'font-size': 14, 'text-anchor': anchor}, text);
    }

    function line(x1, y1, x2, y2, stroke, extra = {}) {
        return node('line', {x1, y1, x2, y2, stroke, ...extra});
    }

    function draw() {
        const n = Number(steps.value);
        const percent = Number(time.value);
        const t = percent / 100;
        const k = Math.floor(n * percent / 100);
        const r = (n * percent % 100) / 100;
        const sqrtN = Math.sqrt(n);
        const value = (walk[k] + (k < n ? r * (walk[k + 1] - walk[k]) : 0)) / sqrtN;
        const variance = (k + r ** 2) / n;
        const path = walk.slice(0, k + 1).map((position, i) => [x(i / n), y(position / sqrtN)]);
        if (r) path.push([x(t), y(value)]);
        svg.replaceChildren(
            line(x(0), y(0), x(1), y(0), muted),
            line(x(0), y(-8), x(0), y(8), muted),
            label(x(0), 28, 'Scaled position', 'start'),
            label(x(0) - 8, y(8) + 5, '8', 'end'),
            label(x(0) - 8, y(0) + 5, '0', 'end'),
            label(x(0) - 8, y(-8) + 5, '−8', 'end'),
            label(x(0), 227, '0'),
            label(x(0.5), 227, '0.5'),
            label(x(1), 227, '1'),
            label(x(0.5), 248, 'Time'),
            node('polyline', {points: path.map(point => point.join(',')).join(' '),
                fill: 'none', stroke: blue, 'stroke-width': 2.5, 'data-visible-points': path.length}),
            node('circle', {cx: x(t), cy: y(value), r: 4, fill: orange})
        );
        figure.querySelector('output[for="ch07-steps"]').textContent = n;
        figure.querySelector('output[for="ch07-time"]').textContent = t.toFixed(2);
        const output = figure.querySelector('[data-reading]');
        output.dataset.variance = variance;
        output.dataset.position = value;
        const varianceDeficit = r * (1 - r) / n;
        output.dataset.varianceDeficit = varianceDeficit;
        output.textContent = 'Seeded position: ' + value.toFixed(4) + ' · Theoretical variance: ' + variance.toFixed(6) +
            ' · Variance deficit: ' + varianceDeficit.toFixed(6);
    }
    steps.addEventListener('input', draw);
    bindFigurePlayback(figure, time, draw, {stepsPerTick: 2, interval: 90});
    draw();
})();
