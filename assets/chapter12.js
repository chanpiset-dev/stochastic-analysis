'use strict';

(() => {
    const figure = document.getElementById('ch12-integral');
    const amount = document.getElementById('ch12-weight');
    const time = document.getElementById('ch12-time');
    const svg = figure.querySelector(':scope > svg');
    const ink = '#26343d';
    const n = 64;
    const middle = n / 2;
    const random = rng(1203);
    const path = [0];
    for (let k = 1; k <= n; k += 1) {
        path.push(path[k - 1] + normal(random) / Math.sqrt(n));
    }
    const lateWeight = path[middle] >= 0 ? 2 : 1;
    const bound = Math.ceil(2 * Math.max(...path.map(Math.abs)) +
        lateWeight * Math.max(...path.slice(middle).map(value => Math.abs(value - path[middle]))));
    const x = k => 44 + 345 * k / n;
    const y = value => 120 - 78 * value / Math.max(1, bound);

    function label(px, py, text, anchor = 'middle') {
        return node('text', {x: px, y: py, fill: ink, 'font-size': 14, 'text-anchor': anchor}, text);
    }
    function line(x1, y1, x2, y2, stroke, extra = {}) {
        return node('line', {x1, y1, x2, y2, stroke, ...extra});
    }
    function curve(values, color) {
        return node('polyline', {points: values.map((value, i) => [x(i), y(value)].join(',')).join(' '),
            stroke: color, fill: 'none', 'stroke-width': 2});
    }

    function draw() {
        const a = Number(amount.value);
        const k = Number(time.value);
        const integral = path.slice(0, k + 1).map((value, i) =>
            i <= middle ? a * value : a * path[middle] + lateWeight * (value - path[middle]));
        const variance = a ** 2 * Math.min(k, middle) / n + 2.5 * Math.max(0, k - middle) / n;
        svg.replaceChildren(
            line(x(0), y(0), x(n), y(0), muted),
            line(x(0), y(-bound), x(0), y(bound), muted),
            line(x(middle), y(-bound), x(middle), y(bound), muted, {'stroke-dasharray': '4 4'}),
            label(x(0), 23, 'Brownian path and weighted sum', 'start'),
            label(x(0) - 7, y(bound) + 4, String(bound), 'end'),
            label(x(0) - 7, y(0) + 4, '0', 'end'),
            label(x(0) - 7, y(-bound) + 4, String(-bound), 'end'),
            label(x(0), 217, '0'),
            label(x(middle), 217, '1/2'),
            label(x(n), 217, '1'),
            label(x(middle), 239, 'Time'),
            curve(path.slice(0, k + 1), muted),
            curve(integral, blue),
            node('circle', {cx: x(k), cy: y(integral[k]), r: 4, fill: blue})
        );
        const output = figure.querySelector('[data-reading]');
        output.dataset.integral = integral[k];
        output.dataset.variance = variance;
        output.dataset.brownian = path[k];
        output.textContent = 'Illustrated integral: ' + integral[k].toFixed(4) +
            ' · Exact variance: ' + variance.toFixed(6) +
            (k >= middle ? ' · Second weight: ' + lateWeight : '');
        figure.querySelector('output[for="ch12-weight"]').textContent = a;
        figure.querySelector('output[for="ch12-time"]').textContent = (k / n).toFixed(3);
    }
    amount.addEventListener('input', draw);
    bindFigurePlayback(figure, time, draw, {stepsPerTick: 2, interval: 125});
    draw();
})();
