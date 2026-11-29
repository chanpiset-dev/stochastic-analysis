'use strict';
(()=>{
 const fig=document.getElementById('ch21-fig-exit');if(!fig)return;
 const NS='http://www.w3.org/2000/svg',svg=fig.querySelector('svg'),pos=fig.querySelector('#ch21-position'),diff=fig.querySelector('#ch21-diffusivity'),out=fig.querySelector('[data-reading]');
 const make=(tag,a={},text)=>{const n=document.createElementNS(NS,tag);for(const [k,v] of Object.entries(a))n.setAttribute(k,v);if(text!==undefined)n.textContent=text;return n;};
 const line=(x1,y1,x2,y2,stroke='#81939d')=>svg.append(make('line',{x1,y1,x2,y2,stroke}));
 const text=(x,y,s,color='#26343d')=>svg.append(make('text',{x,y,fill:color,'font-size':17,'font-family':'system-ui'},s));
 const plot=(f,y0,y1,max,color)=>{let pts=Array.from({length:201},(_,i)=>{const x=i/200;return `${60+520*x},${y1-(y1-y0)*f(x)/max}`;}).join(' ');svg.append(make('polyline',{points:pts,fill:'none',stroke:color,'stroke-width':2.6}));};
 function draw(){let x=+pos.value,D=+diff.value,p=x,t=x*(1-x)/(2*D);svg.replaceChildren();
  line(60,35,60,142);line(60,142,580,142);line(60,200,60,307);line(60,307,580,307);
  for(const n of [0,.5,1]){text(34,142-102*n+4,n.toFixed(1));text(34,307-100*n+4,(n/2).toFixed(2));text(60+n*520,164,n.toFixed(1));text(60+n*520,329,n.toFixed(1));}
  text(60,22,'Probability of exiting at right endpoint','#236b9b');text(60,185,'Expected exit time','#a7482a');text(60,358,'Start x ∈ [0,1]');
  plot(z=>z,40,142,1,'#236b9b');plot(z=>z*(1-z)/(2*D),207,307,.5,'#a7482a');
  for(const [py,col] of [[142-102*p,'#236b9b'],[307-100*t/.5,'#a7482a']])svg.append(make('circle',{cx:60+520*x,cy:py,r:5,fill:col,stroke:'#fff','stroke-width':1.5}));
  const meanText=p.toFixed(2),diffText=D.toFixed(2);pos.nextElementSibling.textContent=meanText;diff.nextElementSibling.textContent=diffText;
  out.dataset.right=String(p);out.dataset.left=String(1-p);out.dataset.mean=String(t);
  out.textContent=`Right exit: ${p.toFixed(4)} · left exit: ${(1-p).toFixed(4)} · mean exit duration: ${t.toFixed(6)} · D = ${D.toFixed(2)}`;
 }
 pos.addEventListener('input',draw);diff.addEventListener('input',draw);draw();
})();
