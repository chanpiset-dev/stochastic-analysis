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
