'use strict';

(() => {
    const byId = id => document.getElementById(id);

    function line(x1, y1, x2, y2, stroke, extra = {}) {
        return node('line', {x1, y1, x2, y2, stroke, ...extra});
    }

    function label(x, y, text, anchor = 'middle') {
        return node('text', {x, y, 'text-anchor': anchor, 'font-size': 13, fill: '#26343d'}, text);
    }

    function bind(inputId, valueId, draw) {
        const input = byId(inputId);
        const update = () => {
            const index = Number(input.value);
            byId(valueId).textContent = String(index);
            draw(index);
        };
        input.addEventListener('input', update);
        update();
    }

    bind('a-tail-index', 'a-tail-index-value', index => {
        const plot = byId('a-tail-plot');
        const x = k => 44 + 33 * k;
        const y = sum => 183 - 132 * sum;
        plot.replaceChildren(
            line(44, y(0), 440, y(0), muted),
            line(44, y(0), 44, y(1), muted),
            line(44, y(1), 440, y(1), orange, {'stroke-dasharray': '5 4'}),
            label(58, 20, 'Partial sum', 'start'),
            label(430, 40, 'Limit = 1', 'end'),
            label(32, 55, '1', 'end'),
            label(32, 187, '0', 'end'),
            label(242, 222, 'Partial-sum index')
        );
        for (const tick of [0, 3, 6, 9, 12]) {
            plot.append(label(x(tick), 201, String(tick)));
        }
        const selected = 1 - 2 ** -index;
        plot.append(line(x(index), y(selected), x(index), y(1), orange, {
            'stroke-width': 2, 'data-tail-gap': 1 - selected
        }));
        for (let k = 0; k <= index; k += 1) {
            const sum = 1 - 2 ** -k;
            const point = node('circle', {
                cx: x(k), cy: y(sum), r: 4, fill: blue, 'data-sum': sum
            });
            point.append(node('title', {}, 'Index ' + k + ', sum ' + sum));
            plot.append(point);
        }
        byId('a-tail-error').textContent = 'Exact tail error: ' + (index === 0 ? '1' : '1/' + 2 ** index);
    });

    bind('a-power', 'a-power-value', exponent => {
        const plot = byId('a-power-plot');
        plot.replaceChildren();
        const y = value => 164 - 120 * value;
        for (const [origin, end, title] of [[43, 1, 'Full interval'], [287, 0.5, 'Restricted interval']]) {
            const x = value => origin + 152 * value;
            plot.append(
                label(x(0.5), 23, title),
                line(x(0), y(0), x(1), y(0), muted),
                line(x(0), y(0), x(0), y(1), muted),
                label(x(0) - 9, y(1) + 4, '1', 'end'),
                label(x(0) - 9, y(0) + 4, '0', 'end'),
                label(x(0), 185, '0'),
                label(x(0.5), 185, '1/2'),
                label(x(1), 185, '1'),
                label(x(0.5), 207, 'Input'),
                line(x(0), y(0), x(end), y(0), orange, {'stroke-width': 3})
            );
            const points = Array.from({length: 81}, (_, index) => {
                const input = end * index / 80;
                return x(input) + ',' + y(input ** exponent);
            });
            if (end === 1) {
                plot.append(
                    node('circle', {cx: x(1), cy: y(0), r: 4, fill: 'white', stroke: orange}),
                    node('circle', {cx: x(1), cy: y(1), r: 5, fill: orange})
                );
            }
            plot.append(node('polyline', {
                points: points.join(' '), fill: 'none', stroke: blue, 'stroke-width': 2,
                'data-end-value': end ** exponent
            }));
        }
        byId('a-power-error').textContent = 'Error from zero on [0, 1/2]: 1/' + 2 ** exponent;
    });
})();
