'use strict';
(()=>{
 const fig=document.getElementById('ch22-fig-potential');if(!fig)return;
 const NS='http://www.w3.org/2000/svg',svg=fig.querySelector('svg'),h=fig.querySelector('#ch22-horizon'),potential=fig.querySelector('#ch22-potential'),out=fig.querySelector('[data-reading]');
 const el=(tag,attrs={},body)=>{const n=document.createElementNS(NS,tag);for(const [k,v] of Object.entries(attrs))n.setAttribute(k,v);if(body!==undefined)n.textContent=body;return n;};
 const split=(c,t)=>{const terminal=Math.exp(-c*t),source=c===0?t/2:-.5*Math.expm1(-c*t)/c;return {terminal,source,total:terminal+source};};
 const px=t=>61+t/4*530,py=y=>267-y/3.2*207;
 const line=(x1,y1,x2,y2,stroke='#81939d')=>svg.append(el('line',{x1,y1,x2,y2,stroke}));
 const label=(x,y,s,color='#26343d')=>svg.append(el('text',{x,y,fill:color,'font-family':'system-ui','font-size':17},s));
 function draw(){const c=+potential.value,t=+h.value,z=split(c,t);svg.replaceChildren();line(61,60,61,267);line(61,267,591,267);
  for(const time of [0,1,2,3,4]){const x=px(time);line(x,267,x,272);label(x-3,290,String(time));}
  for(const val of [0,1,2,3.2]){const y=py(val);line(56,y,61,y);label(24,y+4,String(val));}
  label(61,26,'Exact contribution · payoff units');label(465,314,'Remaining time h');
  for(const [key,color] of [['terminal','#236b9b'],['source','#ad751d'],['total','#a7482a']]){
   const pts=Array.from({length:201},(_,i)=>{const v=i*.02;return px(v).toFixed(2)+','+py(split(c,v)[key]).toFixed(2);}).join(' ');
   svg.append(el('polyline',{points:pts,fill:'none',stroke:color,'stroke-width':2.5}));
   svg.append(el('circle',{cx:px(t),cy:py(z[key]),r:5,fill:color,stroke:'#fff','stroke-width':1}));
  }
  label(290,43,'● Terminal','#236b9b');label(390,43,'● Source','#ad751d');label(490,43,'● Total','#a7482a');
  h.nextElementSibling.textContent=t.toFixed(2);potential.nextElementSibling.textContent=c.toFixed(2);
  for(const key of ['terminal','source','total'])out.dataset[key]=String(z[key]);
  out.textContent=`Terminal = ${z.terminal.toFixed(6)} · source = ${z.source.toFixed(6)} · total = ${z.total.toFixed(6)}`;
 }
 h.addEventListener('input',draw);potential.addEventListener('input',draw);draw();
})();
