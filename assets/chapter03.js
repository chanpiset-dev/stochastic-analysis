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
    const second = document.getElementById('ch03-dice-second');
    const separate = document.getElementById('ch03-dice-separate');
    const copy = document.getElementById('ch03-dice-copy');
    function drawDice() {
        const firstLimit = Number(cutoff.value);
        second.disabled = !separate.checked;
        if (second.disabled) second.value = cutoff.value;
        const secondLimit = Number(second.value);
        const copied = copy.checked;
        const svg = dice.querySelector('svg');
        svg.replaceChildren(
            label(157, 25, 'Horizontal marginal'),
            label(305, 33, 'Vertical marginal'),
            label(157, 286, 'First die face'),
            label(305, 53, 'Probability 1/6'),
            label(25, 77, 'Second die', 'start')
        );
        for (let i = 1; i <= 6; i += 1) {
            const x = 65 + (i - 1) * 31;
            const y = 247 - i * 27;
            svg.append(
                label(x + 14, 268, String(i)),
                label(53, y + 17, String(i)),
                rect(x, 40, 28, 22, i <= firstLimit ? blue : muted, {'data-marginal': 'horizontal'}),
                rect(258, y, 31, 24, i <= secondLimit ? blue : muted, {'data-marginal': 'vertical'})
            );
            for (let j = 1; j <= 6; j += 1) {
                const possible = !copied || i === j;
                const selected = possible && i <= firstLimit && j <= secondLimit;
                const row = 247 - j * 27;
                svg.append(rect(x, row, 28, 24, selected ? blue : '#dce3e6', {
                    'data-outcome': i + ',' + j, 'data-selected': String(selected),
                    'data-possible': String(possible)
                }));
                if (!possible) {
                    svg.append(line(x + 9, row + 7, x + 19, row + 17, muted),
                        line(x + 19, row + 7, x + 9, row + 17, muted));
                }
            }
        }
        dice.querySelector('output[for="ch03-dice-cutoff"]').textContent = firstLimit;
        dice.querySelector('output[for="ch03-dice-second"]').textContent = secondLimit;
        const joint = copied ? Math.min(firstLimit, secondLimit) + '/6' : firstLimit * secondLimit + '/36';
        const marginal = firstLimit === secondLimit ? 'Each marginal: ' + firstLimit + '/6' :
            'First marginal: ' + firstLimit + '/6 · Second marginal: ' + secondLimit + '/6';
        dice.querySelector('[data-reading]').textContent = 'Joint probability: ' + joint + ' · ' + marginal;
    }
    [cutoff, second, separate, copy].forEach(input => input.addEventListener('input', drawDice));
    drawDice();

    const covariance = document.getElementById('ch03-cov');
    const weight = document.getElementById('ch03-cov-weight');
    const scale = document.getElementById('ch03-cov-scale');
    const format = value => String(Number(value.toFixed(3)));
    function drawCovariance() {
        const b = Number(weight.value);
        scale.disabled = covariance.querySelector('input[name="ch03-noise"]:checked').value === '0';
        const sigma = scale.disabled ? 0 : Number(scale.value);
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
        covariance.querySelector('output[for="ch03-cov-weight"]').textContent = b;
        covariance.querySelector('output[for="ch03-cov-scale"]').textContent = sigma;
        const variance = b ** 2 + sigma ** 2;
        const reading = covariance.querySelector('[data-reading]');
        reading.textContent = 'Covariance: [[' + [1, b].join(', ') + '], [' +
            [b, format(variance)].join(', ') + ']] · Determinant: ' + format(sigma ** 2);
        reading.dataset.covariance = [1, b, b, format(variance)].join(',');
        const correlation = variance === 0 ? 'undefined' : format(b / Math.sqrt(variance));
        covariance.querySelector('[data-covariance-summary]').textContent =
            'Rank: ' + (sigma === 0 ? 1 : 2) + ' · Correlation: ' + correlation;
    }
    weight.addEventListener('input', drawCovariance);
    scale.addEventListener('input', drawCovariance);
    covariance.querySelectorAll('input[type="radio"]').forEach(input => {
        input.addEventListener('change', drawCovariance);
    });
    drawCovariance();
})();
