'use strict';

(() => {
    const figure = document.getElementById('ch27-discount');
    const rate = figure.querySelector('#ch27-rate');
    const time = figure.querySelector('#ch27-time');
    const svg = figure.querySelector(':scope > svg');
    const reading = figure.querySelector('[data-reading]');
    const drift = 0.25;
    const volatility = 0.5;
    const x = t => 44 + 346 * t;
    const y = value => 201 - 110 * (value - 0.35);
    const axis = (x1, y1, x2, y2) => node('line', {x1, y1, x2, y2, stroke: muted});
    const label = (px, py, value) => node('text',
        {x: px, y: py, fill: '#26343d', 'font-size': 14, 'text-anchor': 'middle'}, value);
    function curve(points, color, width) {
        return node('polyline', {points: points.map(([t, value]) => [x(t), y(value)].join(',')).join(' '),
            fill: 'none', stroke: color, 'stroke-width': width});
    }

    function draw() {
        const r = Number(rate.value);
        const t = Number(time.value) / 4;
        const n = Number(time.value) * 10;
        const grid = Array.from({length: n + 1}, (_, j) => j / 40);
        const rawMean = Math.exp(drift * t);
        const account = Math.exp(r * t);
        const discountMean = rawMean / account;
        const quantileAt = (u, z) => Math.exp((drift - r - volatility ** 2 / 2) * u + volatility * Math.sqrt(u) * z);
        svg.replaceChildren(
            axis(x(0), y(0.35), x(1), y(0.35)), axis(x(0), y(0.35), x(0), y(1.7)),
            label(218, 22, 'Reference means and discounted quantiles'),
            ...[0.5, 1, 1.5].map(value => label(25, y(value) + 4, String(value))),
            ...[0, 0.5, 1].map(u => label(x(u), 219, String(u))),
            label(218, 240, 'Elapsed time'),
            curve(grid.map(u => [u, Math.exp(drift * u)]), blue, 2),
            curve(grid.map(u => [u, Math.exp((drift - r) * u)]), orange, 2),
            ...[-0.67449, 0.67449].map(z => curve(grid.map(u => [u, quantileAt(u, z)]), muted, 1)),
            node('circle', {cx: x(t), cy: y(discountMean), r: 4, fill: orange})
        );
        figure.querySelector('output[for="ch27-time"]').textContent = t.toFixed(2);
        figure.querySelector('output[for="ch27-rate"]').textContent = r.toFixed(2);
        Object.assign(reading.dataset, {rawMean, account, discountMean});
        reading.textContent = 'Reference mean: ' + rawMean.toFixed(4) + ' · Account: ' +
            account.toFixed(4) + ' · Discounted mean: ' + discountMean.toFixed(4);
    }
    rate.addEventListener('input', draw);
    bindFigurePlayback(figure, time, draw, {interval: 650});
    draw();
})();
