'use strict';

(() => {
    const figure = document.getElementById('ch06-walk');
    const horizonInput = document.getElementById('ch06-horizon');
    const barrierInput = document.getElementById('ch06-barrier');
    const svg = figure.querySelector(':scope > svg');
    const ink = '#26343d';
    const x = time => 47 + 353 * time / 12;
    const y = value => 123 - 7 * value;
    const random = rng(716);
    const path = [0];
    for (let k = 1; k <= 12; k += 1) {
        path.push(path[k - 1] + (random() < 0.5 ? -1 : 1));
    }

    function exactStats(horizon, barrier) {
        let hitCount = 0;
        let stoppedSum = 0;
        let terminalAbsSum = 0;
        const paths = 2 ** horizon;
        for (let code = 0; code < paths; code += 1) {
            let value = 0;
            let firstHit = null;
            for (let k = 0; k < horizon; k += 1) {
                value += (code & (1 << k)) ? 1 : -1;
                if (firstHit === null && Math.abs(value) >= barrier) firstHit = value;
            }
            hitCount += Number(firstHit !== null);
            stoppedSum += firstHit ?? value;
            terminalAbsSum += Math.abs(value);
        }
        return {hitCount, stoppedSum, terminalAbsSum, paths};
    }

    function line(x1, y1, x2, y2, stroke, extra = {}) {
        return node('line', {x1, y1, x2, y2, stroke, ...extra});
    }

    function label(px, py, text, anchor = 'middle') {
        return node('text', {x: px, y: py, fill: ink, 'font-size': 14, 'text-anchor': anchor}, text);
    }

    function pathLine(points, color, attributes = {}) {
        return node('polyline', {points: points.map((value, time) => [x(time), y(value)].join(',')).join(' '),
            fill: 'none', stroke: color, 'stroke-width': 2.5, ...attributes});
    }

    function draw() {
        const horizon = Number(horizonInput.value);
        const barrier = Number(barrierInput.value);
        const visible = path.slice(0, horizon + 1);
        const hit = visible.findIndex(value => Math.abs(value) >= barrier);
        const stop = hit === -1 ? horizon : hit;
        const stopped = visible.map((value, time) => time <= stop ? value : visible[stop]);
        svg.replaceChildren(
            line(x(0), y(0), x(12), y(0), muted),
            line(x(0), y(-12), x(0), y(12), muted),
            line(x(0), y(barrier), x(12), y(barrier), muted, {'stroke-dasharray': '5 4'}),
            line(x(0), y(-barrier), x(12), y(-barrier), muted, {'stroke-dasharray': '5 4'}),
            label(x(0), 24, 'Walk position', 'start'),
            label(x(0) - 8, y(12) + 4, '12', 'end'),
            label(x(0) - 8, y(0) + 4, '0', 'end'),
            label(x(0) - 8, y(-12) + 4, '−12', 'end'),
            label(x(0), 225, '0'),
            label(x(6), 225, '6'),
            label(x(12), 225, '12'),
            label(x(6), 246, 'Step'),
            pathLine(visible, blue),
            pathLine(stopped, orange, {'stroke-dasharray': '6 4'}),
            node('circle', {cx: x(stop), cy: y(stopped[stop]), r: 4, fill: orange, 'data-stop': stop})
        );
        figure.querySelector('output[for="ch06-horizon"]').textContent = horizon;
        figure.querySelector('output[for="ch06-barrier"]').textContent = barrier;
        const result = exactStats(horizon, barrier);
        const output = figure.querySelector('[data-reading]');
        output.dataset.hits = result.hitCount;
        output.dataset.total = result.paths;
        output.dataset.stoppedSum = result.stoppedSum;
        output.dataset.terminalAbs = result.terminalAbsSum;
        output.textContent = 'Exact crossing probability: ' + result.hitCount + '/' + result.paths +
            ' · Doob bound: ' + (Math.min(1, result.terminalAbsSum / (result.paths * barrier))).toFixed(4) +
            ' · Exact stopped mean: ' + result.stoppedSum / result.paths;
    }

    bindFigurePlayback(figure, horizonInput, draw, {stepsPerTick: 1, interval: 260});
    barrierInput.addEventListener('input', draw);
    draw();
})();
