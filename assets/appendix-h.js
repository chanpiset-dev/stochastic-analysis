'use strict';
(()=>{
 const f=document.getElementById('apph-replay'), seed=f.querySelector('#apph-seed'), count=f.querySelector('#apph-count'), svg=f.querySelector('svg'), out=f.querySelector('[data-reading]');
 const x=i=>48+340*i/32, y=u=>205-160*u;
 const line=(x1,y1,x2,y2,stroke,extra={})=>node('line',{x1,y1,x2,y2,stroke,...extra});
 const label=(x,y,t)=>node('text',{x,y,'text-anchor':'middle','font-size':14,fill:'#26343d'},t);
 function draw(){
  const s=Number(seed.value), n=Number(count.value), r=rng(s), values=Array.from({length:n},()=>r());
  svg.replaceChildren(line(x(0),y(0),x(32),y(0),muted),line(x(0),y(0),x(0),y(1),muted),line(x(0),y(.5),x(32),y(.5),orange,{'stroke-dasharray':'5 4'}),label(210,22,'Uniform output'),label(28,y(1)+4,'1'),label(28,y(.5)+4,'0.5'),label(28,y(0)+4,'0'),...([0,8,16,24,32].map(i=>label(x(i),225,String(i)))),label(210,246,'Draw index'),...values.map((u,i)=>node('circle',{cx:x(i+1),cy:y(u),r:3.5,fill:blue})));
  f.querySelector('output[for="apph-seed"]').textContent=s; f.querySelector('output[for="apph-count"]').textContent=n;
  out.dataset.values=JSON.stringify(values); out.textContent=n?`Draws: ${n} · Last output: ${values[n-1].toFixed(8)} · Mean: ${(values.reduce((a,b)=>a+b,0)/n).toFixed(6)}`:'No draws yet; mean undefined.';
 }
 seed.addEventListener('input',draw);count.addEventListener('input',draw);f.querySelector('#apph-reset').addEventListener('click',()=>{count.value=0;draw()});draw();
})();
