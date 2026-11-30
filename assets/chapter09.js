'use strict';

(() => {
    const figure = document.getElementById('ch09-variation');
    const mesh = document.getElementById('ch09-mesh');
    const horizon = document.getElementById('ch09-horizon');
    const svg = figure.querySelector(':scope > svg');
    const random = rng(911);
    const fineCount = 1024;
    const path = [0];
    for (let k = 1; k <= fineCount; k += 1) {
        path.push(path[k - 1] + normal(random) / Math.sqrt(fineCount));
    }
    const bound = Math.max(2, Math.ceil(Math.max(...path.map(Math.abs))));
    const x = t => 45 + 351 * t;
    const y = value => 119 - 76 * value / bound;
    const ink = '#26343d';

    function label(px, py, text, anchor = 'middle') {
        return node('text', {x: px, y: py, fill: ink, 'font-size': 14, 'text-anchor': anchor}, text);
    }
    function line(x1, y1, x2, y2, stroke) {
        return node('line', {x1, y1, x2, y2, stroke});
    }
    function curve(points, stroke, weight) {
        return node('polyline', {points: points.map(([t, value]) => [x(t), y(value)].join(',')).join(' '),
            fill: 'none', stroke, 'stroke-width': weight});
    }

    function draw() {
        const quarter = Number(horizon.value);
        const end = quarter / 4;
        const finest = quarter * fineCount / 4;
        const divisions = 2 ** Number(mesh.value);
        const stride = finest / divisions;
        const sampled = end === 0 ? [[0, 0]] :
            Array.from({length: divisions + 1}, (_, i) => [end * i / divisions, path[i * stride]]);
        let squared = 0;
        let absolute = 0;
        for (let i = 1; i < sampled.length; i += 1) {
            const delta = sampled[i][1] - sampled[i - 1][1];
            squared += delta ** 2;
            absolute += Math.abs(delta);
        }

        svg.replaceChildren(
            line(x(0), y(0), x(1), y(0), muted),
            line(x(0), y(-bound), x(0), y(bound), muted),
            label(x(0), 23, 'Position', 'start'),
            label(x(0) - 8, y(bound) + 5, String(bound), 'end'),
            label(x(0) - 8, y(0) + 5, '0', 'end'),
            label(x(0) - 8, y(-bound) + 5, String(-bound), 'end'),
            label(x(0), 213, '0'),
            label(x(0.5), 213, '0.5'),
            label(x(1), 213, '1'),
            label(x(0.5), 236, 'Time'),
            curve(path.slice(0, finest + 1).map((value, i) => [i / fineCount, value]), muted, 1.4),
            curve(sampled, blue, 2)
        );
        sampled.forEach(([t, value]) => {
            svg.append(node('circle', {cx: x(t), cy: y(value), r: 2, fill: blue, 'data-node-value': value}));
        });
        figure.querySelector('output[for="ch09-mesh"]').textContent = divisions;
        figure.querySelector('output[for="ch09-horizon"]').textContent = end.toFixed(2);
        const output = figure.querySelector('[data-reading]');
        output.dataset.squared = squared;
        output.dataset.absolute = absolute;
        output.dataset.expected = end;
        output.dataset.variance = 2 * end ** 2 / divisions;
        output.textContent = 'Squared sum: ' + squared.toFixed(4) +
            ' · Expected: ' + end.toFixed(2) + ' · Theoretical variance: ' +
            Number(output.dataset.variance).toPrecision(4) + ' · Absolute sum: ' + absolute.toFixed(4);
    }

    mesh.addEventListener('input', draw);
    bindFigurePlayback(figure, horizon, draw, {stepsPerTick: 1, interval: 650});
    draw();
})();
