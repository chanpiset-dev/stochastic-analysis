'use strict';
function rng(seed){return ()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed+.5)/4294967296}}
function normal(r){return Math.sqrt(-2*Math.log(r()))*Math.cos(2*Math.PI*r())}
const blue='#236b9b', muted='#899ba6', orange='#a7482a';
const node=(tag,attrs={},text='')=>{const n=document.createElementNS('http://www.w3.org/2000/svg',tag);for(const [k,v] of Object.entries(attrs))n.setAttribute(k,v);if(text)n.textContent=text;return n};
const LabScheduler=(()=>{let active=null;return {start(pause,tick,ms){if(active)active.pause();const id=setInterval(tick,ms);active={id,pause};return id},stop(id){clearInterval(id);if(active?.id===id)active=null}}})();

function twiceStandardNormalTail(start) {
    if (start >= 10) return 0;
    // Simpson integration of twice the standard normal upper tail.
    const count = 512;
    const step = (10 - start) / count;
    const integrand = z => Math.exp(-(z ** 2) / 2);
    let sum = integrand(start) + integrand(10);
    for (let i = 1; i < count; i += 1) {
        sum += (i % 2 ? 4 : 2) * integrand(start + i * step);
    }
    return Math.sqrt(2 / Math.PI) * step * sum / 3;
}

function bindFigurePlayback(figure, time, draw, {stepsPerTick = 1, interval = 180} = {}) {
    const play = figure.querySelector('[data-play]');
    const pauseButton = figure.querySelector('[data-pause]');
    const reset = figure.querySelector('[data-reset]');
    const motionNote = figure.querySelector('[data-motion-note]');
    const motion = matchMedia('(prefers-reduced-motion: reduce)');
    const min = Number(time.min);
    const max = Number(time.max);
    const step = Number(time.step);
    let timer = null;

    function updateControls() {
        play.disabled = timer !== null || motion.matches;
        pauseButton.disabled = timer === null;
        motionNote.hidden = !motion.matches;
    }

    function pause() {
        LabScheduler.stop(timer);
        timer = null;
        updateControls();
    }

    play.addEventListener('click', () => {
        if (timer !== null || motion.matches) return;
        if (Number(time.value) >= max) {
            time.value = min;
            draw();
        }
        timer = LabScheduler.start(pause, () => {
            const index = Math.round((Number(time.value) - min) / step);
            time.value = Math.min(max, min + (index + stepsPerTick) * step);
            draw();
            if (Number(time.value) >= max) pause();
        }, interval);
        updateControls();
        pauseButton.focus({preventScroll: true});
    });
    pauseButton.addEventListener('click', () => {
        pause();
        play.focus({preventScroll: true});
    });
    reset.addEventListener('click', () => {
        pause();
        time.value = min;
        draw();
    });
    time.addEventListener('input', () => {
        pause();
        draw();
    });
    motion.addEventListener('change', pause);
    document.addEventListener('visibilitychange', () => {
        if (document.hidden) pause();
    });
    updateControls();
}
