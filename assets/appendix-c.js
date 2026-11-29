'use strict';

(() => {
    const input = document.getElementById('c-picard-index');
    const plot = document.getElementById('c-picard-plot');
    const x = t => 48 + 384 * t;
    const y = value => 182 - 66 * (value - 1);

    function picard(t, index) {
        let term = 1;
        let sum = 1;
        for (let k = 1; k <= index; k += 1) {
            term *= t / k;
            sum += term;
        }
        return sum;
    }

    function curve(fn, color, pattern, label) {
        const points = Array.from({length: 81}, (_, i) => {
            const time = i / 80;
            return x(time) + ',' + y(fn(time));
        });
        const path = node('polyline', {
            points: points.join(' '), stroke: color, fill: 'none', 'stroke-width': 2.5,
            'stroke-dasharray': pattern, 'data-curve': label, 'data-end-value': fn(1)
        });
        path.append(node('title', {}, label));
        return path;
    }

    function text(x, y, value, anchor = 'middle') {
        return node('text', {x, y, 'text-anchor': anchor, 'font-size': 14, fill: '#26343d'}, value);
    }

    function draw() {
        const index = Number(input.value);
        document.getElementById('c-picard-index-value').textContent = String(index);
        plot.replaceChildren(
            node('line', {x1: x(0), y1: y(1), x2: x(1), y2: y(1), stroke: muted}),
            node('line', {x1: x(0), y1: y(1), x2: x(0), y2: y(3), stroke: muted}),
            text(48, 26, 'Solution value', 'start'),
            text(x(0) - 9, y(1) + 4, '1', 'end'),
            text(x(0) - 9, y(2) + 4, '2', 'end'),
            text(x(0) - 9, y(3) + 4, '3', 'end'),
            text(x(0), 205, '0'),
            text(x(0.5), 205, '1/2'),
            text(x(1), 205, '1'),
            text(x(0.5), 227, 'Time'),
            curve(Math.exp, blue, 'none', 'Exact exponential'),
            curve(t => picard(t, index), orange, '7 4', 'Selected Picard iterate')
        );
        const endpoint = picard(1, index);
        let remainderBound = Math.E;
        for (let k = 2; k <= index + 1; k += 1) remainderBound /= k;
        document.getElementById('c-picard-result').textContent =
            'Approximation at time 1: ' + endpoint.toFixed(9) +
            ' · Error: ' + (Math.E - endpoint).toExponential(3) +
            ' · Error bound: ' + remainderBound.toExponential(3);
    }

    input.addEventListener('input', draw);
    draw();
})();
