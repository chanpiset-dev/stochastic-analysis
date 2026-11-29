'use strict';

(() => {
    const figure = document.getElementById('ch16-convergence');
    const rate = figure.querySelector('#ch16-rate');
    const refinement = figure.querySelector('#ch16-refinement');
    const svg = figure.querySelector(':scope > svg');
    const reading = figure.querySelector('[data-reading]');
    const minLevel = 2;
    const maxLevel = 8;
    const x = level => 53 + 335 * (level - minLevel) / (maxLevel - minLevel);
    const y = error => 45 + 150 * (0 - Math.log10(error)) / 3.5;
    const label = (px, py, text) => node('text',
        {x: px, y: py, fill: '#26343d', 'font-size': 14, 'text-anchor': 'middle'}, text);
    const axis = (x1, y1, x2, y2) => node('line', {x1, y1, x2, y2, stroke: muted});

    function rms(a, level) {
        const count = 2 ** level;
        const z = a / count;
        const unitMean = -Math.expm1(-z) / z;
        const unitMeanSquare = -Math.expm1(-2 * z) / (2 * z);
        let squaredError = ((1 - z) ** count - Math.exp(-a)) ** 2;
        for (let k = 0; k < count; k += 1) {
            const weight = (1 - z) ** k;
            const endpoint = Math.exp(-z * k);
            const mean = endpoint * unitMean;
            const variance = endpoint ** 2 * (unitMeanSquare - unitMean ** 2);
            squaredError += ((weight - mean) ** 2 + variance) / count;
        }
        return Math.sqrt(squaredError);
    }

    function draw() {
        const a = Number(rate.value);
        const selected = Number(refinement.value);
        const levels = Array.from({length: maxLevel - minLevel + 1}, (_, index) => minLevel + index);
        const errors = levels.map(level => rms(a, level));
        const selectedError = errors[selected - minLevel];
        const points = errors.map((error, index) => [x(levels[index]), y(error)].join(',')).join(' ');
        svg.replaceChildren(
            axis(x(minLevel), 195, x(maxLevel), 195), axis(x(minLevel), 195, x(minLevel), 45),
            label(218, 23, 'Coupled Euler endpoint error (log–log)'),
            ...[1, 0.1, 0.01, 0.001].map(error => label(27, y(error) + 4, String(error))),
            ...[2, 4, 6, 8].map(level => label(x(level), 218, String(2 ** level))),
            label(218, 240, 'Number of time steps'),
            node('line', {
                x1: x(minLevel), x2: x(maxLevel), y1: y(errors[0]),
                y2: y(errors[0] / (2 ** (maxLevel - minLevel))), stroke: orange, 'stroke-dasharray': '5 4'
            }),
            node('polyline', {points, fill: 'none', stroke: blue, 'stroke-width': 2}),
            node('circle', {cx: x(selected), cy: y(selectedError), r: 4, fill: blue})
        );
        figure.querySelector('output[for="ch16-rate"]').textContent = a.toFixed(2);
        figure.querySelector('output[for="ch16-refinement"]').textContent = 2 ** selected;
        Object.assign(reading.dataset, {error: selectedError, steps: 2 ** selected});
        reading.textContent = 'Root mean-square endpoint error: ' + selectedError.toExponential(4);
    }

    rate.addEventListener('input', draw);
    refinement.addEventListener('input', draw);
    draw();
})();
