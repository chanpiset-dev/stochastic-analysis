'use strict';

(() => {
    const figure = document.getElementById('ch14-synchronous');
    const rate = figure.querySelector('#ch14-rate');
    const time = figure.querySelector('#ch14-time');
    const svg = figure.querySelector(':scope > svg');
    const reading = figure.querySelector('[data-reading]');
    const random = rng(1403);
    const count = 64;
    const shocks = Array.from({length: count}, () => normal(random));
    const firstStart = 1.5;
    const secondStart = -1;
    const x = t => 43 + 352 * t;
    const y = value => 119 - 34 * value;
    const axis = (x1, y1, x2, y2) => node('line', {x1, y1, x2, y2, stroke: muted});
    const label = (px, py, text) => node('text',
        {x: px, y: py, fill: '#26343d', 'text-anchor': 'middle', 'font-size': 14}, text);
    const curve = (points, color) => node('polyline', {
        points: points.map((value, j) => [x(j / count), y(value)].join(',')).join(' '),
        fill: 'none', stroke: color, 'stroke-width': 2
    });

    function draw() {
        const a = Number(rate.value);
        const last = Number(time.value) * count / 4;
        const elapsed = last / count;
        const multiplier = Math.exp(-a / count);
        const noiseScale = Math.sqrt(-Math.expm1(-2 * a / count) / (2 * a));
        const first = [firstStart];
        const second = [secondStart];
        for (let j = 0; j < last; j += 1) {
            const innovation = noiseScale * shocks[j];
            first.push(multiplier * first[j] + innovation);
            second.push(multiplier * second[j] + innovation);
        }
        const firstValue = first[last];
        const secondValue = second[last];
        const weight = Math.exp(-2 * a * elapsed);
        const moment = weight * firstStart ** 2 - Math.expm1(-2 * a * elapsed) / (2 * a);
        const bound = Math.max(firstStart ** 2, 1 / (2 * a));

        svg.replaceChildren(
            axis(x(0), y(0), x(1), y(0)), axis(x(0), y(-2.5), x(0), y(2.5)),
            label(226, 23, 'Solutions driven by shared noise'),
            label(28, y(2) + 4, '2'), label(28, y(0) + 4, '0'), label(28, y(-2) + 4, '−2'),
            label(x(0), 221, '0'), label(x(0.5), 221, '0.5'), label(x(1), 221, '1'),
            label(218, 240, 'Elapsed time'),
            curve(first, blue), curve(second, orange),
            node('circle', {cx: x(elapsed), cy: y(firstValue), r: 4, fill: blue}),
            node('circle', {cx: x(elapsed), cy: y(secondValue), r: 4, fill: orange})
        );
        figure.querySelector('output[for="ch14-time"]').textContent = elapsed.toFixed(2);
        figure.querySelector('output[for="ch14-rate"]').textContent = a.toFixed(3);
        Object.assign(reading.dataset, {first: firstValue, second: secondValue, moment, bound});
        reading.textContent = 'Path separation: ' + (firstValue - secondValue).toFixed(4) +
            ' · Blue second moment: ' + moment.toFixed(4) + ' · Bound: ' + bound.toFixed(4);
    }

    rate.addEventListener('input', draw);
    bindFigurePlayback(figure, time, draw, {stepsPerTick: 1, interval: 650});
    draw();
})();
