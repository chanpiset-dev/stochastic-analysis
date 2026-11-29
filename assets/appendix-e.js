'use strict';

(() => {
    const figure = document.getElementById('e-monte-carlo');
    const size = document.getElementById('e-sample-size');
    const svg = figure.querySelector(':scope > svg');
    const ink = '#26343d';
    const x = n => 45 + 344 * (n - 1) / 127;
    const y = mean => 190 - 144 * mean;

    function label(px, py, text, anchor = 'middle') {
        return node('text', {x: px, y: py, 'text-anchor': anchor, 'font-size': 14, fill: ink}, text);
    }

    function line(x1, y1, x2, y2, stroke, extra = {}) {
        return node('line', {x1, y1, x2, y2, stroke, ...extra});
    }

    function draw() {
        const seed = Number(figure.querySelector('input[name="e-seed"]:checked').value);
        const n = Number(size.value);
        const random = rng(seed);
        let total = 0;
        const means = Array.from({length: n}, (_, i) => {
            total += random();
            return total / (i + 1);
        });
        const bounds = sign => Array.from({length: 128}, (_, i) => {
            const k = i + 1;
            return [x(k), y(0.5 + sign / Math.sqrt(12 * k))].join(',');
        });
        const upper = bounds(1);
        const lower = bounds(-1).reverse();
        const estimate = means[n - 1];

        svg.replaceChildren(
            node('polygon', {points: upper.concat(lower).join(' '), fill: blue, opacity: 0.15}),
            line(x(1), y(0), x(128), y(0), ink),
            line(x(1), y(0), x(1), y(1), ink),
            line(x(1), y(0.5), x(128), y(0.5), orange, {'stroke-dasharray': '6 4'}),
            label(x(1), 23, 'Integrand mean', 'start'),
            label(x(1) - 7, y(1) + 5, '1', 'end'),
            label(x(1) - 7, y(0.5) + 5, '0.5', 'end'),
            label(x(1) - 7, y(0) + 5, '0', 'end'),
            label(x(1), 211, '1'),
            label(x(64), 211, '64'),
            label(x(128), 211, '128'),
            label(x(64), 235, 'Sample size'),
            node('polyline', {points: means.map((mean, i) => [x(i + 1), y(mean)].join(',')).join(' '),
                fill: 'none', stroke: blue, 'stroke-width': 2.5}),
            node('circle', {cx: x(n), cy: y(estimate), r: 4, fill: blue})
        );
        figure.querySelector('.parameter-value').textContent = n;
        const output = figure.querySelector('[data-reading]');
        output.dataset.estimate = estimate;
        output.dataset.variance = 1 / (12 * n);
        output.textContent = 'Estimate: ' + estimate.toFixed(5) + ' · Exact variance: 1/' + (12 * n);
    }

    size.addEventListener('input', draw);
    figure.querySelectorAll('input[type="radio"]').forEach(input => input.addEventListener('change', draw));
    draw();
})();
