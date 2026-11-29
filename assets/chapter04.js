'use strict';

(() => {
    const ink = '#26343d';

    function bind(id, draw) {
        const figure = document.getElementById(id);
        const input = figure.querySelector('input');
        const svg = figure.querySelector(':scope > svg');
        const output = figure.querySelector('[data-reading]');
        function update() {
            const n = Number(input.value);
            figure.querySelector('.parameter-value').textContent = n;
            output.textContent = draw(svg, n, output);
        }
        input.addEventListener('input', update);
        update();
    }

    function chart(svg, xMin, xMax, yMax, axes) {
        const x = value => 46 + 365 * (value - xMin) / (xMax - xMin);
        const y = value => 184 - 138 * value / yMax;
        function label(px, py, text, anchor = 'middle') {
            svg.append(node('text', {x: px, y: py, 'text-anchor': anchor, 'font-size': 14, fill: ink}, text));
        }
        function line(a, b, c, d, stroke, extra = {}) {
            svg.append(node('line', {x1: x(a), y1: y(b), x2: x(c), y2: y(d), stroke, ...extra}));
        }
        function bar(left, right, height, color, extra = {}) {
            svg.append(node('rect', {x: x(left), y: y(height), width: x(right) - x(left),
                height: y(0) - y(height), fill: color, ...extra}));
        }
        function curve(points, color) {
            svg.append(node('polyline', {points: points.map(([a, b]) => [x(a), y(b)].join(',')).join(' '),
                stroke: color, fill: 'none', 'stroke-width': 2}));
        }
        svg.replaceChildren();
        line(xMin, 0, xMax, 0, ink);
        line(xMin, 0, xMin, yMax, ink);
        for (const tick of axes.ticks) label(x(tick), 205, String(tick));
        label(x(xMin) - 7, y(0) + 4, '0', 'end');
        label(x(xMin) - 7, y(yMax) + 4, String(yMax), 'end');
        label(x(xMin), 25, axes.y, 'start');
        label(x((xMin + xMax) / 2), 230, axes.x);
        return {x, y, line, bar, curve};
    }

    bind('ch04-typewriter', (svg, n, output) => {
        const level = Math.floor(Math.log2(n + 1));
        const bins = 2 ** level;
        const cell = n - bins + 1;
        const left = cell / bins;
        const right = (cell + 1) / bins;
        const outcome = 3 / 8;
        const included = left <= outcome && outcome < right;
        const c = chart(svg, 0, 1, 1, {x: 'Outcome', y: 'Indicator value', ticks: [0, 0.5, 1]});
        c.bar(left, right, 1, blue, {opacity: 0.25, 'data-left': left, 'data-right': right});
        c.line(left, 1, right, 1, blue, {'stroke-width': 3});
        for (const [position, fill] of [[left, blue], [right, '#fcfcfb']]) {
            svg.append(node('circle', {cx: c.x(position), cy: c.y(1), r: 4, fill, stroke: blue}));
        }
        c.line(outcome, 0, outcome, 1, orange, {'stroke-dasharray': '4 3'});
        svg.append(node('circle', {cx: c.x(outcome), cy: c.y(Number(included)), r: 4, fill: orange}));
        output.dataset.included = Number(included);
        return 'Interval probability: 1/' + bins + ' · Indicator at 3/8: ' + Number(included);
    });

    const random = rng(20261129);
    let total = 0;
    const sampleMeans = Array.from({length: 128}, (_, k) => {
        total += Number(random() < 0.5);
        return [k + 1, total / (k + 1)];
    });

    bind('ch04-mean', (svg, n, output) => {
        const c = chart(svg, 0, 128, 1, {x: 'Sample size', y: 'Bernoulli average', ticks: [0, 32, 64, 96, 128]});
        c.line(0, 0.5, 128, 0.5, orange, {'stroke-dasharray': '5 4'});
        c.curve(sampleMeans.slice(0, n), blue);
        const mean = sampleMeans[n - 1][1];
        svg.append(node('circle', {cx: c.x(n), cy: c.y(mean), r: 4, fill: blue}));
        output.dataset.mean = mean;
        return 'Observed average: ' + mean.toFixed(4) + ' · Exact variance: 1/' + (4 * n);
    });

    bind('ch04-normal', (svg, n, output) => {
        const c = chart(svg, -8.25, 8.25, 0.45, {x: 'Standardized sum', y: 'Mass per bar width / density', ticks: [-8, -4, 0, 4, 8]});
        const width = 2 / Math.sqrt(n);
        let mass = 2 ** -n;
        for (let k = 0; k <= n; k += 1) {
            const z = (2 * k - n) / Math.sqrt(n);
            c.bar(z - width / 2, z + width / 2, mass / width, blue, {
                opacity: 0.35, 'data-mass': mass, 'data-location': z
            });
            mass *= (n - k) / (k + 1);
        }
        const normal = Array.from({length: 161}, (_, i) => {
            const z = (i - 80) / 10;
            return [z, Math.exp(-(z ** 2) / 2) / Math.sqrt(2 * Math.PI)];
        });
        c.curve(normal, orange);
        output.dataset.width = width;
        return 'Number of masses: ' + (n + 1) + ' · Exact variance: 1';
    });
})();
