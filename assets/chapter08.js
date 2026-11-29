'use strict';

(() => {
    const figure = document.getElementById('ch08-dyadic');
    const input = document.getElementById('ch08-level');
    const svg = figure.querySelector(':scope > svg');
    const random = rng(812);
    const ink = '#26343d';
    const levels = [[{value: 0, coeff: []}, {value: normal(random), coeff: [1]}]];
    let nextInnovation = 1;

    for (let level = 1; level <= 6; level += 1) {
        const old = levels[level - 1];
        const refined = [old[0]];
        const scale = Math.sqrt(1 / (4 * (old.length - 1)));
        for (let i = 0; i < old.length - 1; i += 1) {
            const left = old[i];
            const right = old[i + 1];
            const coeff = Array.from({length: nextInnovation + 1}, (_, k) =>
                ((left.coeff[k] ?? 0) + (right.coeff[k] ?? 0)) / 2
            );
            coeff[nextInnovation] = scale;
            nextInnovation += 1;
            refined.push({value: (left.value + right.value) / 2 + scale * normal(random), coeff}, right);
        }
        levels.push(refined);
    }

    const bound = Math.max(2, Math.ceil(Math.max(...levels.at(-1).map(point => Math.abs(point.value)))));
    const x = t => 47 + 349 * t;
    const y = value => 123 - 77 * value / bound;

    function label(px, py, text, anchor = 'middle') {
        return node('text', {x: px, y: py, fill: ink, 'font-size': 14, 'text-anchor': anchor}, text);
    }
    function line(x1, y1, x2, y2, stroke) {
        return node('line', {x1, y1, x2, y2, stroke});
    }
    function covariance(left, right) {
        return left.coeff.reduce((sum, value, i) => sum + value * (right.coeff[i] ?? 0), 0);
    }

    function draw() {
        const level = Number(input.value);
        const points = levels[level];
        const count = points.length - 1;
        const index = Math.floor(count / 2);
        const time = index / count;
        const cov = covariance(points[index], points[count]);
        svg.replaceChildren(
            line(x(0), y(0), x(1), y(0), muted),
            line(x(0), y(-bound), x(0), y(bound), muted),
            label(x(0), 24, 'Brownian value', 'start'),
            label(x(0) - 8, y(bound) + 4, String(bound), 'end'),
            label(x(0) - 8, y(0) + 4, '0', 'end'),
            label(x(0) - 8, y(-bound) + 4, String(-bound), 'end'),
            label(x(0), 220, '0'),
            label(x(0.5), 220, '1/2'),
            label(x(1), 220, '1'),
            label(x(0.5), 242, 'Time'),
            node('polyline', {
                points: points.map((point, i) => [x(i / count), y(point.value)].join(',')).join(' '),
                fill: 'none', stroke: blue, 'stroke-width': 2
            })
        );
        points.forEach((point, i) => {
            svg.append(node('circle', {
                cx: x(i / count), cy: y(point.value), r: Math.min(4, 100 / count),
                fill: level > 0 && i % 2 ? orange : blue, 'data-node': i, 'data-value': point.value,
                'data-variance': covariance(point, point)
            }));
        });
        figure.querySelector('.parameter-value').textContent = level;
        const reading = figure.querySelector('[data-reading]');
        reading.dataset.covariance = cov;
        reading.dataset.time = time;
        reading.textContent = 'Grid points: ' + points.length + ' · Covariance of values at ' + time +
            ' and 1: ' + cov.toFixed(6);
    }
    input.addEventListener('input', draw);
    draw();
})();
