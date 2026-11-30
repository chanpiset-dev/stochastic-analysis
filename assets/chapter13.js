'use strict';

(() => {
    const figure = document.getElementById('ch13-correction');
    const horizon = document.getElementById('ch13-time');
    const refinement = document.getElementById('ch13-refinement');
    const svg = figure.querySelector(':scope > svg');
    const random = rng(1301);
    const fineCount = 256;
    const path = [0];
    for (let k = 1; k <= fineCount; k += 1) {
        path.push(path[k - 1] + normal(random) / Math.sqrt(fineCount));
    }

    function sample(quarter, level) {
        const end = quarter * fineCount / 4;
        const count = 2 ** level;
        const stride = end / count;
        let left = 0;
        let square = 0;
        const points = [[0, 0]];
        for (let j = 0; j < count && stride > 0; j += 1) {
            const start = j * stride;
            const delta = path[start + stride] - path[start];
            left += 2 * path[start] * delta;
            square += delta ** 2;
            points.push([(start + stride) / fineCount, left]);
        }
        return {end, left, square, points};
    }
    const correctedPath = path.map((value, index) => [index / fineCount, value ** 2 - index / fineCount]);
    const candidates = correctedPath.map(point => Math.abs(point[1]));
    for (let q = 1; q <= 4; q += 1) {
        for (let m = 0; m <= 6; m += 1) {
            candidates.push(...sample(q, m).points.map(point => Math.abs(point[1])));
        }
    }
    const bound = Math.max(1, Math.ceil(Math.max(...candidates)));
    const ink = '#26343d';
    const x = t => 45 + 347 * t;
    const y = value => 122 - 76 * value / bound;

    function label(px, py, text, anchor = 'middle') {
        return node('text', {x: px, y: py, fill: ink, 'font-size': 14, 'text-anchor': anchor}, text);
    }
    function line(x1, y1, x2, y2) {
        return node('line', {x1, y1, x2, y2, stroke: muted});
    }
    function curve(points, color) {
        return node('polyline', {points: points.map(([t, value]) => [x(t), y(value)].join(',')).join(' '),
            fill: 'none', stroke: color, 'stroke-width': 2});
    }

    function draw() {
        const q = Number(horizon.value);
        const level = Number(refinement.value);
        const {end, left, square, points} = sample(q, level);
        const corrected = correctedPath[end][1];
        svg.replaceChildren(
            line(x(0), y(0), x(1), y(0)), line(x(0), y(-bound), x(0), y(bound)),
            label(x(0), 24, 'Corrected square and weighted sum', 'start'),
            label(x(0) - 8, y(bound) + 4, String(bound), 'end'),
            label(x(0) - 8, y(0) + 4, '0', 'end'),
            label(x(0) - 8, y(-bound) + 4, String(-bound), 'end'),
            label(x(0), 218, '0'), label(x(0.5), 218, '0.5'), label(x(1), 218, '1'),
            label(x(0.5), 239, 'Elapsed time'),
            curve(correctedPath.slice(0, end + 1), blue),
            curve(points, orange),
            node('circle', {cx: x(q / 4), cy: y(left), r: 4, fill: orange})
        );
        figure.querySelector('output[for="ch13-time"]').textContent = (q / 4).toFixed(2);
        figure.querySelector('output[for="ch13-refinement"]').textContent = 2 ** level;
        const reading = figure.querySelector('[data-reading]');
        reading.dataset.brownian = path[end];
        reading.dataset.left = left;
        reading.dataset.squared = square;
        reading.dataset.corrected = corrected;
        const rms = (q / 4) * Math.sqrt(2 / 2 ** level);
        reading.dataset.rms = rms;
        reading.textContent = 'Corrected square: ' + corrected.toFixed(4) +
            ' · Weighted sum: ' + left.toFixed(4) + ' · Squared-increment sum: ' + square.toFixed(4) +
            ' · Model RMS gap: ' + rms.toFixed(4);
    }
    bindFigurePlayback(figure, horizon, draw, {stepsPerTick: 1, interval: 650});
    refinement.addEventListener('input', draw);
    draw();
})();
