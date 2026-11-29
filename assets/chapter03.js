'use strict';

(() => {
    const ink = '#26343d';
    function label(x, y, text, anchor = 'middle') {
        return node('text', {x, y, 'text-anchor': anchor, 'font-size': 14, fill: ink}, text);
    }
    function line(x1, y1, x2, y2, stroke, extra = {}) {
        return node('line', {x1, y1, x2, y2, stroke, ...extra});
    }
    function rect(x, y, width, height, fill, attributes = {}) {
        return node('rect', {x, y, width, height, fill, ...attributes});
    }

    const dice = document.getElementById('ch03-dice');
    const cutoff = document.getElementById('ch03-dice-cutoff');
    function drawDice() {
        const limit = Number(cutoff.value);
        const svg = dice.querySelector('svg');
        svg.replaceChildren(
            label(157, 25, 'Horizontal marginal'),
            label(305, 33, 'Vertical marginal'),
            label(157, 286, 'First die face'),
            label(305, 53, 'Probability 1/6'),
            label(25, 67, 'Second die', 'start')
        );
        for (let i = 1; i <= 6; i += 1) {
            const x = 65 + (i - 1) * 31;
            const y = 247 - i * 27;
            const barColor = i <= limit ? blue : muted;
            svg.append(
                label(x + 14, 268, String(i)),
                label(53, y + 17, String(i)),
                rect(x, 40, 28, 22, barColor, {'data-marginal': 'horizontal'}),
                rect(258, y, 31, 24, barColor, {'data-marginal': 'vertical'})
            );
            for (let j = 1; j <= 6; j += 1) {
                const selected = i <= limit && j <= limit;
                svg.append(rect(x, 247 - j * 27, 28, 24, selected ? blue : '#dce3e6', {
                    'data-outcome': i + ',' + j, 'data-selected': String(selected)
                }));
            }
        }
        dice.querySelector('.parameter-value').textContent = limit;
        dice.querySelector('[data-reading]').textContent = 'Joint probability: ' + limit ** 2 +
            '/36 · Each marginal: ' + limit + '/6';
    }
    cutoff.addEventListener('input', drawDice);
    drawDice();

    const covariance = document.getElementById('ch03-cov');
    const weight = document.getElementById('ch03-cov-weight');
    function drawCovariance() {
        const b = Number(weight.value);
        const sigma = Number(covariance.querySelector('input[name="ch03-noise"]:checked').value);
        const x = value => 208 + 42 * value;
        const y = value => 143 - 42 * value;
        const points = Array.from({length: 129}, (_, i) => {
            const angle = 2 * Math.PI * i / 128;
            const z1 = Math.cos(angle);
            const z2 = Math.sin(angle);
            return [x(z1), y(b * z1 + sigma * z2)].join(',');
        }).join(' ');
        covariance.querySelector(':scope > svg').replaceChildren(
            line(x(-2.4), y(0), x(2.4), y(0), muted),
            line(x(0), y(-2.4), x(0), y(2.4), muted),
            label(x(0), 27, 'Second coordinate'),
            label(x(0), 265, 'First coordinate'),
            label(x(-2), y(0) + 19, '−2'),
            label(x(2), y(0) + 19, '2'),
            label(x(0) - 12, y(-2), '−2', 'end'),
            label(x(0) - 12, y(2), '2', 'end'),
            node('polyline', {points, fill: 'none', stroke: sigma ? blue : orange, 'stroke-width': 3})
        );
        covariance.querySelector('.parameter-value').textContent = b;
        const variance = b ** 2 + sigma ** 2;
        const reading = covariance.querySelector('[data-reading]');
        reading.textContent = 'Covariance: [[' + [1, b].join(', ') + '], [' +
            [b, variance].join(', ') + ']] · Determinant: ' + sigma ** 2;
        reading.dataset.covariance = [1, b, b, variance].join(',');
    }
    weight.addEventListener('input', drawCovariance);
    covariance.querySelectorAll('input[type="radio"]').forEach(input => {
        input.addEventListener('change', drawCovariance);
    });
    drawCovariance();
})();
