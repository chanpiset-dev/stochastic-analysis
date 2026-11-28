'use strict';
function rng(seed){return ()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed+.5)/4294967296}}
function normal(r){return Math.sqrt(-2*Math.log(r()))*Math.cos(2*Math.PI*r())}
const blue='#236b9b', muted='#899ba6', orange='#a7482a';
const node=(tag,attrs={},text='')=>{const n=document.createElementNS('http://www.w3.org/2000/svg',tag);for(const [k,v] of Object.entries(attrs))n.setAttribute(k,v);if(text)n.textContent=text;return n};
const LabScheduler=(()=>{let active=null;return {start(pause,tick,ms){if(active)active.pause();const id=setInterval(tick,ms);active={id,pause};return id},stop(id){clearInterval(id);if(active?.id===id)active=null}}})();
