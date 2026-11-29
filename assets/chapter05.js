'use strict';

(() => {
    const figure = document.getElementById('ch05-partition');
    const svg = figure.querySelector(':scope > svg');
    const reading = figure.querySelector('[data-reading]');
    const values = [0, 2, 4, 8];
    const weights = [1, 2, 3, 4];
    const edges = [0, 1, 3, 6, 10];
    const x = weight => 44 + 34 * weight;
    const y = value => 184 - 17 * value;
    const ink = '#26343d';

    function label(px, py, text, anchor = 'middle') {
        return node('text', {x: px, y: py, fill: ink, 'font-size': 14, 'text-anchor': anchor}, text);
    }

    function draw() {
        const groups = Number(figure.querySelector('input:checked').value);
        const cellSize = values.length / groups;
        svg.replaceChildren(
            node('line', {x1: x(0), y1: y(0), x2: x(10), y2: y(0), stroke: ink}),
            node('line', {x1: x(0), y1: y(0), x2: x(0), y2: y(8), stroke: ink}),
            label(x(0), 22, 'Value and conditional mean', 'start'),
            label(x(0) - 8, y(8) + 4, '8', 'end'),
            label(x(0) - 8, y(4) + 4, '4', 'end'),
            label(x(0) - 8, y(0) + 4, '0', 'end'),
            label(x(5), 229, 'Outcome probability by width')
        );
        for (let i = 0; i < values.length; i += 1) {
            svg.append(
                node('rect', {x: x(edges[i]), y: y(values[i]), width: 34 * weights[i],
                    height: y(0) - y(values[i]), fill: muted, opacity: 0.28}),
                label(x(edges[i] + weights[i] / 2), 205, weights[i] + '/10')
            );
        }
        const means = [];
        let mass = 0;
        for (let start = 0; start < values.length; start += cellSize) {
            const end = start + cellSize;
            const weight = edges[end] - edges[start];
            const numerator = values.slice(start, end).reduce((sum, value, i) => sum + value * weights[start + i], 0);
            const mean = numerator / weight;
            means.push(mean);
            mass += numerator;
            svg.append(node('line', {x1: x(edges[start]), y1: y(mean), x2: x(edges[end]), y2: y(mean),
                stroke: blue, 'stroke-width': 3, 'data-mean': mean, 'data-weight': weight}));
        }
        reading.textContent = 'Cell means: ' + means.map(value => Number(value.toFixed(4))).join(', ') +
            ' · Overall mean: ' + mass / 10;
    }
    figure.querySelectorAll('input').forEach(input => input.addEventListener('change', draw));
    draw();
})();
