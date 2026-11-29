'use strict';

(() => {
    const ink = '#26343d';
    const paper = '#fcfcfb';

    function chart(svg, {left = 42, right = 390, min = 0, max = 1, title = 'Value'} = {}) {
        const x = t => left + (right - left) * t;
        const y = v => 186 - 145 * (v - min) / (max - min);
        function line(a, b, c, d, color = ink, extra = {}) {
            svg.append(node('line', {x1: x(a), y1: y(b), x2: x(c), y2: y(d), stroke: color, ...extra}));
        }
        function rect(a, b, c, d, color, opacity = 0.25) {
            svg.append(node('rect', {x: x(a), y: y(d), width: x(c) - x(a), height: y(b) - y(d), fill: color, opacity}));
        }
        function polygon(points, color, opacity = 0.25) {
            svg.append(node('polygon', {points: points.map(([t, v]) => [x(t), y(v)].join(',')).join(' '), fill: color, opacity}));
        }
        function label(px, py, text, anchor = 'middle') {
            svg.append(node('text', {x: px, y: py, fill: ink, 'font-size': 14, 'text-anchor': anchor}, text));
        }
        function curve(fn, color = ink) {
            const points = Array.from({length: 81}, (_, i) => [x(i / 80), y(fn(i / 80))].join(','));
            svg.append(node('polyline', {points: points.join(' '), fill: 'none', stroke: color, 'stroke-width': 2}));
        }
        function point(t, value, color, filled = true) {
            svg.append(node('circle', {cx: x(t), cy: y(value), r: 2.8, fill: filled ? color : paper, stroke: color}));
        }
        function step(a, b, height, color) {
            line(a, height, b, height, color, {'stroke-width': 2});
            for (const [t, filled] of [[a, true], [b, false]]) {
                point(t, height, color, filled);
            }
        }
        line(0, min, 1, min);
        line(0, min, 0, max);
        label(left, 24, title, 'start');
        for (const t of [0, 0.5, 1]) {
            label(x(t), 205, String(t));
        }
        for (const v of new Set([min, 0, max])) {
            label(left - 6, y(v) + 4, String(v), 'end');
        }
        label(x(0.5), 224, 'Input');
        return {line, rect, polygon, curve, point, step};
    }

    const figures = {
        simple(svg) {
            const c = chart(svg, {max: 2, title: 'Simple function'});
            c.rect(0, 0, 0.25, 2, blue);
            c.rect(0.25, 0, 1, 1, orange);
            c.step(0, 0.25, 2, blue);
            c.step(0.25, 1, 1, orange);
            c.point(1, 1, orange);
            return 'Integral: 5/4';
        },
        partitions(svg) {
            const vertical = chart(svg, {left: 30, right: 208, title: 'Input slices'});
            const horizontal = chart(svg, {left: 274, right: 452, title: 'Value levels'});
            for (let i = 0; i < 4; i += 1) {
                const lower = i / 4;
                const upper = (i + 1) / 4;
                vertical.rect(lower, 0, upper, lower ** 2, blue, 0.18 + 0.12 * i);
                horizontal.rect(Math.sqrt(upper), lower, 1, upper, orange, 0.18 + 0.12 * i);
            }
            vertical.curve(t => t ** 2);
            horizontal.curve(t => t ** 2);
            return 'Four slices and four levels';
        },
        monotone(svg, level) {
            const c = chart(svg, {title: 'Square function and lower steps'});
            const bins = 2 ** level;
            for (let i = 0; i < bins; i += 1) {
                const a = i / bins;
                const b = (i + 1) / bins;
                c.rect(a, 0, b, a ** 2, blue, 0.12);
                c.step(a, b, a ** 2, blue);
            }
            c.curve(t => t ** 2);
            c.point(1, 1, blue);
            const area = (bins - 1) * (2 * bins - 1) / (6 * bins ** 2);
            return 'Step integral: ' + area.toFixed(6) + ' · Target: 1/3';
        },
        spike(svg, n) {
            const c = chart(svg, {max: 8, title: 'Spike height'});
            c.rect(0, 0, 1 / n, n, blue);
            c.line(0, n, 1 / n, n, blue, {'stroke-width': 2});
            c.point(0, n, blue, false);
            c.point(1 / n, n, blue);
            return 'Width: 1/' + n + ' · Height: ' + n + ' · Integral: 1';
        },
        signed(svg) {
            const c = chart(svg, {min: -0.5, max: 0.5, title: 'Signed function'});
            c.line(0, 0, 1, 0, muted);
            c.polygon([[0, 0], [0, -0.5], [0.5, 0]], orange);
            c.polygon([[0.5, 0], [1, 0.5], [1, 0]], blue);
            c.curve(t => t - 0.5);
            return 'Positive part: 1/8 · Negative part: 1/8 · Integral: 0';
        },
        dominated(svg, n) {
            const c = chart(svg, {title: 'Powers under the constant bound'});
            c.line(0, 1, 1, 1, orange, {'stroke-dasharray': '6 4'});
            c.curve(t => t ** n, blue);
            return 'Integral: 1/' + (n + 1);
        },
        triangle(svg, percent) {
            const c = chart(svg, {left: 135, right: 280, title: 'Unit triangle'});
            const section = percent / 100;
            c.polygon([[0, 0], [1, 0], [1, 1]], blue);
            c.curve(t => t);
            c.line(section, 0, section, section, orange, {'stroke-width': 3});
            return 'Section length: ' + section.toFixed(2) + ' · Triangle area: 1/2';
        }
    };

    for (const figure of document.querySelectorAll('[data-integral-figure]')) {
        const input = figure.querySelector('input');
        const svg = figure.querySelector('svg');
        function render() {
            svg.replaceChildren();
            const value = input ? Number(input.value) : undefined;
            if (input) figure.querySelector('.parameter-value').textContent = value;
            figure.querySelector('[data-reading]').textContent = figures[figure.dataset.integralFigure](svg, value);
        }
        input?.addEventListener('input', render);
        render();
    }
})();
