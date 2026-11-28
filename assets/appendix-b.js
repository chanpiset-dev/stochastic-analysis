'use strict';

(() => {
    const ink = '#26343d';

    function line(x1, y1, x2, y2, stroke, extra = {}) {
        return node('line', {x1, y1, x2, y2, stroke, ...extra});
    }

    function label(x, y, text, anchor = 'middle') {
        return node('text', {x, y, 'text-anchor': anchor, 'font-size': 14, fill: ink}, text);
    }

    function bind(id, draw) {
        const figure = document.getElementById(id);
        const input = figure.querySelector('input');
        function update() {
            const value = Number(input.value);
            figure.querySelector('.parameter-value').textContent = value;
            figure.querySelector('[data-reading]').textContent = draw(figure.querySelector('svg'), value);
        }
        input.addEventListener('input', update);
        update();
    }

    bind('b-norm', (svg, p) => {
        const x = t => 46 + 334 * t;
        const y = v => 190 - 150 * v;
        const curve = Array.from({length: 81}, (_, i) => {
            const t = i / 80;
            return [x(t), y(t ** p)].join(',');
        }).join(' ');
        svg.replaceChildren(
            node('polygon', {points: curve + ' ' + [x(1), y(0)].join(','), fill: blue, opacity: 0.24}),
            node('polyline', {points: curve, fill: 'none', stroke: blue, 'stroke-width': 2}),
            line(x(0), y(0), x(1), y(0), ink),
            line(x(0), y(0), x(0), y(1), ink),
            label(x(0), 25, 'Power of the identity', 'start'),
            label(x(0) - 8, y(1) + 5, '1', 'end'),
            label(x(0), 208, '0'),
            label(x(1), 208, '1'),
            label(x(0.5), 230, 'Input')
        );
        return 'Integral: 1/' + (p + 1) + ' · Norm: ' + (1 / (p + 1)) ** (1 / p);
    });

    bind('b-projection', (svg, height) => {
        const x = t => 100 + 39 * t;
        const y = v => 197 - 39 * v;
        const projection = (3 + height) / 2;
        const originalSquare = 9 + height ** 2;
        const projectedSquare = 2 * projection ** 2;
        const residualSquare = (3 - projection) ** 2 + (height - projection) ** 2;
        svg.replaceChildren(
            line(x(0), y(0), x(4), y(0), ink),
            line(x(0), y(0), x(0), y(4), ink),
            line(x(0), y(0), x(4), y(4), blue),
            line(x(0), y(0), x(3), y(height), muted, {'stroke-dasharray': '5 4'}),
            line(x(3), y(height), x(projection), y(projection), orange, {'stroke-width': 3, 'data-residual-square': residualSquare}),
            node('circle', {cx: x(3), cy: y(height), r: 5, fill: ink}),
            node('circle', {cx: x(projection), cy: y(projection), r: 5, fill: blue, 'data-coordinate': projection}),
            label(x(0), 217, '0'),
            label(x(4), 217, '4'),
            label(x(0) - 8, y(4) + 4, '4', 'end'),
            label(x(2), 236, 'Horizontal coordinate'),
            label(x(0), 25, 'Vertical coordinate', 'start')
        );
        return 'Projection: (' + projection + ', ' + projection + ') · Squared lengths: ' +
            originalSquare + ' = ' + projectedSquare + ' + ' + residualSquare;
    });
})();
