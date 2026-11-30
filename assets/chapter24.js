"use strict";(()=>{const f=document.getElementById('ch24-fig');if(!f)return;const s=f.querySelector('svg'),a=f.querySelector('input'),o=f.querySelector('[data-reading]');const el=(tag,attrs,txt)=>{const e=document.createElementNS('http://www.w3.org/2000/svg',tag);Object.entries(attrs).forEach(([k,v])=>e.setAttribute(k,v));if(txt!==undefined)e.textContent=txt;s.append(e);};function draw(){const p=+a.value,fn=x=>(1-x*x)/(2*p);s.replaceChildren();const X=x=>65+(x-(-1))/(1-(-1))*530,Y=y=>265-y/2*210;const line=(x1,y1,x2,y2)=>el('line',{x1,y1,x2,y2,stroke:'#81939d'});const text=(x,y,t)=>el('text',{x,y,fill:'#526675','font-size':18},t);line(65,55,65,265);line(65,265,595,265);for(let i=0;i<=4;i++){let x=-1+(1-(-1))*i/4,y=2*i/4;line(X(x),265,X(x),271);text(X(x)-12,290,x.toFixed(1));line(59,Y(y),65,Y(y));text(5,Y(y)+5,y.toFixed(2));}text(65,25,'Mean exit time');el('text',{x:595,y:320,'text-anchor':'end',fill:'#526675','font-size':18},'Starting position x');el('polyline',{points:Array.from({length:201},(_,i)=>{let x=-1+(1-(-1))*i/200;return X(x)+','+Y(fn(x));}).join(' '),fill:'none',stroke:'#236b9b','stroke-width':3});a.nextElementSibling.textContent=p.toFixed(2);const b=1/(2*p);o.dataset.benchmark=b;o.textContent='Exact benchmark: '+b.toFixed(6);}a.addEventListener('input',draw);draw();})();
(()=>{const f=document.getElementById('ch24-extra');if(!f)return;const a=f.querySelector('input'),s=f.querySelector('svg'),o=f.querySelector('[data-extra-reading]');function el(tag,attrs,t){const e=document.createElementNS('http://www.w3.org/2000/svg',tag);for(const [k,v] of Object.entries(attrs))e.setAttribute(k,v);if(t!==undefined)e.textContent=t;s.append(e);}function draw(){const p=+a.value;s.replaceChildren();const lo=-Math.SQRT2,hi=0,top=1,fn=x=>(x*x-1)**2;const start = -1;
    const panelsPerSide = 1000;
    const edges = Array.from({length: 2 * panelsPerSide + 1}, (_, i) => {
        if (i <= panelsPerSide) return lo + (start - lo) * i / panelsPerSide;
        return start + (hi - start) * (i - panelsPerSide) / panelsPerSide;
    });
    const panels = edges.slice(1).map((right, i) => ({
        width: right - edges[i],
        potential: fn((right + edges[i]) / 2)
    }));
    const scale = [0];
    for (const panel of panels) {
        scale.push(scale.at(-1) + panel.width * Math.exp(panel.potential / p));
    }
    const startScale = scale[panelsPerSide];
    const totalScale = scale.at(-1);
    const val = panels.reduce((sum, panel, i) => {
        const midpointScale = (scale[i] + scale[i + 1]) / 2;
        const green = Math.min(startScale, midpointScale)
            * (totalScale - Math.max(startScale, midpointScale)) / totalScale;
        return sum + green * Math.exp(-panel.potential / p) * panel.width / p;
    }, 0);
    const label='Potential',reading='Mean exit time (quadrature): ';const X=x=>65+530*(x-lo)/(hi-lo),Y=y=>265-210*y/top;el('path',{d:'M65 55V265H595',fill:'none',stroke:'#81939d'});for(let i=0;i<=4;i++){const x=lo+(hi-lo)*i/4,y=top*i/4;el('text',{x:X(x),y:290,'text-anchor':'middle','font-size':17,fill:'#526675'},x.toFixed(1));el('text',{x:55,y:Y(y)+5,'text-anchor':'end','font-size':17,fill:'#526675'},y.toFixed(2));}el('text',{x:65,y:25,'font-size':18,fill:'#526675'},label);el('text',{x:595,y:320,'text-anchor':'end','font-size':18,fill:'#526675'},'Position');el('polyline',{points:Array.from({length:201},(_,i)=>{const x=lo+(hi-lo)*i/200;return X(x)+','+Y(fn(x));}).join(' '),fill:'none',stroke:'#236b9b','stroke-width':3});a.nextElementSibling.textContent=p.toFixed(2);o.dataset.benchmark=val;o.textContent=reading+val.toFixed(6);}a.addEventListener('input',draw);draw();})();