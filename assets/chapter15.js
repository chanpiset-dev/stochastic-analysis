'use strict';

(() => {
    const figure = document.getElementById('ch15-ou');
    const time = figure.querySelector('#ch15-time');
    const rate = figure.querySelector('#ch15-rate');
    const svg = figure.querySelector(':scope > svg');
    const reading = figure.querySelector('[data-reading]');
    const random = rng(1507);
    const count = 48;
    const start = 1.75;
    const shocks = Array.from({length: 6}, () => Array.from({length: count}, () => normal(random)));
    const x = t => 43 + 350 * t;
    const y = value => 119 - 24 * value;
    const label = (px, py, text) => node('text',
        {x: px, y: py, fill: '#26343d', 'font-size': 14, 'text-anchor': 'middle'}, text);
    const axis = (x1, y1, x2, y2) => node('line', {x1, y1, x2, y2, stroke: muted});
    const coordinates = points => points.map(([t, value]) => [x(t), y(value)].join(',')).join(' ');
    const curve = (points, color, width) => node('polyline', {
        points: coordinates(points), fill: 'none', stroke: color, 'stroke-width': width
    });

    function draw() {
        const theta = Number(rate.value);
        const elapsed = Number(time.value) / 4;
        const last = elapsed * count;
        const meanAt = t => start * Math.exp(-theta * t);
        const varianceAt = t => -Math.expm1(-2 * theta * t) / (2 * theta);
        const stepMultiplier = Math.exp(-theta / count);
        const stepScale = Math.sqrt(varianceAt(1 / count));
        const grid = Array.from({length: last + 1}, (_, j) => j / count);
        const bandEdge = sign => grid.map(t => [t, meanAt(t) + sign * 1.96 * Math.sqrt(varianceAt(t))]);
        const band = [...bandEdge(1), ...bandEdge(-1).reverse()];
        const paths = shocks.map(row => {
            let state = start;
            const points = [[0, start]];
            for (let j = 0; j < last; j += 1) {
                state = stepMultiplier * state + stepScale * row[j];
                points.push([grid[j + 1], state]);
            }
            return points;
        });
        const mean = meanAt(elapsed);
        const variance = varianceAt(elapsed);
        svg.replaceChildren(
            axis(x(0), y(0), x(1), y(0)), axis(x(0), y(-3.5), x(0), y(3.5)),
            label(219, 23, 'Paths and pointwise Gaussian intervals'),
            label(27, y(3) + 4, '3'), label(27, y(0) + 4, '0'), label(27, y(-3) + 4, '−3'),
            label(x(0), 221, '0'), label(x(0.5), 221, '0.5'), label(x(1), 221, '1'),
            label(218, 240, 'Elapsed time'),
            node('polygon', {points: coordinates(band), fill: blue, opacity: 0.14}),
            ...paths.map(path => curve(path, blue, 1)),
            curve(grid.map(t => [t, meanAt(t)]), orange, 2.5),
            node('circle', {cx: x(elapsed), cy: y(mean), r: 4, fill: orange})
        );
        figure.querySelector('output[for="ch15-time"]').textContent = elapsed.toFixed(2);
        figure.querySelector('output[for="ch15-rate"]').textContent = theta.toFixed(2);
        Object.assign(reading.dataset, {mean, variance});
        reading.textContent = 'Mean: ' + mean.toFixed(4) + ' · Variance: ' + variance.toFixed(4);
    }
    bindFigurePlayback(figure, time, draw, {stepsPerTick: 1, interval: 650});
    rate.addEventListener('input', draw);
    draw();
})();
