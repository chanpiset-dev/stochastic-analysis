'use strict';
(() => {
  const NS='http://www.w3.org/2000/svg', ink='#26343d', muted='#53636b', blue='#236b9b', red='#a7482a', gold='#ad751d';
  const gaussian=(x,q,v)=>Math.exp(-0.5*(x-q)**2/v)/Math.sqrt(2*Math.PI*v);
  const moments=(q0,v0,t)=>({q:q0*Math.exp(-t),v:1+(v0-1)*Math.exp(-2*t)});
  const current=(x,q,v)=>((-x)+(x-q)/v)*gaussian(x,q,v);
  function node(tag,attrs={},body){const e=document.createElementNS(NS,tag);for(const [k,v] of Object.entries(attrs))e.setAttribute(k,String(v));if(body!==undefined)e.textContent=body;return e;}
  function label(svg,x,y,text,{anchor='start',color=ink,size=16}={}){svg.append(node('text',{x,y,fill:color,'font-size':size,'text-anchor':anchor},text));}
  function line(svg,x1,y1,x2,y2,color=muted,dash=''){svg.append(node('line',{x1,y1,x2,y2,stroke:color,'stroke-width':1,'stroke-dasharray':dash}));}
  function plot(svg,fn,{xmin=-8,xmax=8,ymin,ymax,x0=66,x1=610,y0,y1,color=blue,dash='',count=321}){
    const pts=Array.from({length:count},(_,i)=>{const x=xmin+(xmax-xmin)*i/(count-1),y=Math.max(ymin,Math.min(ymax,fn(x)));return (x0+(x-xmin)/(xmax-xmin)*(x1-x0)).toFixed(2)+','+(y1-(y-ymin)/(ymax-ymin)*(y1-y0)).toFixed(2);}).join(' ');
    svg.append(node('polyline',{points:pts,fill:'none',stroke:color,'stroke-width':2,'stroke-dasharray':dash}));
  }
  function axes(svg,{y0,y1,ymin,ymax,subtitle,units='x',midzero=false}){
    const px=x=>66+(x+8)/16*544,py=y=>y1-(y-ymin)/(ymax-ymin)*(y1-y0);
    line(svg,66,y0,66,y1);line(svg,66,y1,610,y1);if(midzero)line(svg,66,py(0),610,py(0),'#9aa6ad','4 4');
    for(const x of [-8,-4,0,4,8]){line(svg,px(x),y1,px(x),y1+4);label(svg,px(x),y1+17,String(x),{anchor:'middle',size:15});}
    for(const y of [ymin,(ymin+ymax)/2,ymax]){line(svg,62,py(y),66,py(y));label(svg,57,py(y)+4,Number(y.toFixed(2)).toString(),{anchor:'end',size:15});}
    label(svg,66,y0-12,subtitle,{size:18});label(svg,610,y1+30,units,{anchor:'end'});
  }
  // Abramowitz and Stegun 7.1.26: |error in erf| <= 1.5e-7, CDF <= 7.5e-8.
  const erf=x=>{const sign=x<0?-1:1; x=Math.abs(x);const t=1/(1+0.3275911*x);return sign*(1-(((((1.061405429*t-1.453152027)*t)+1.421413741)*t-0.284496736)*t+0.254829592)*t*Math.exp(-x*x));};
  const cdf=z=>.5*(1+erf(z/Math.SQRT2));
  const mass=(q,v)=>cdf((1-q)/Math.sqrt(v))-cdf((-1-q)/Math.sqrt(v));
  const fmt=x=>Number(x).toFixed(6);
  const cur=document.querySelector('#ch20-fig-current');
  if(cur){
    const svg=cur.querySelector('svg'),out=cur.querySelector('[data-reading]'),time=cur.querySelector('#ch20-current-time'),mean=cur.querySelector('#ch20-mean'),variance=cur.querySelector('#ch20-variance'),play=cur.querySelector('[data-action=play]');let timer=null;
    const motion=matchMedia('(prefers-reduced-motion: reduce)');
    // The isolated figure fixture loads this chapter script without the shared assets.
    const scheduler = typeof LabScheduler === 'undefined'
      ? {start: (_pause, tick, delay) => setInterval(tick, delay), stop: id => clearInterval(id)}
      : LabScheduler;
    const stop=()=>{if(timer!==null){scheduler.stop(timer);timer=null;}play.textContent=motion.matches?'Playback off (reduced motion)':'Play';};
    function draw(){const t=+time.value,q0=+mean.value,v0=+variance.value,{q,v}=moments(q0,v0,t);svg.replaceChildren();
      axes(svg,{y0:65,y1:251,ymin:0,ymax:.85,subtitle:'Density ρ(t, x) · probability per unit x'});
      plot(svg,x=>gaussian(x,q0,v0),{y0:65,y1:251,ymin:0,ymax:.85,color:muted,dash:'5 4'});
      plot(svg,x=>gaussian(x,0,1),{y0:65,y1:251,ymin:0,ymax:.85,color:gold,dash:'2 5'});
      plot(svg,x=>gaussian(x,q,v),{y0:65,y1:251,ymin:0,ymax:.85,color:blue});
      label(svg,70,37,'● Evolving',{color:blue});label(svg,220,37,'— Initial (dashed)',{color:muted});label(svg,426,37,'— Stationary (dotted)',{color:gold});
      axes(svg,{y0:322,y1:479,ymin:-4,ymax:4,subtitle:'Signed current J(t, x) · probability / time',midzero:true});
      plot(svg,x=>current(x,q,v),{y0:322,y1:479,ymin:-4,ymax:4,color:red});
      const flux=current(-1,q,v)-current(1,q,v),m=mass(q,v);
      time.nextElementSibling.textContent=t.toFixed(2);mean.nextElementSibling.textContent=q0.toFixed(2);variance.nextElementSibling.textContent=v0.toFixed(2);
      out.dataset.q=fmt(q);out.dataset.v=fmt(v);out.dataset.mass=fmt(m);out.dataset.flux=fmt(flux);
      out.textContent=`Mean q(t) = ${q.toFixed(4)} · variance v(t) = ${v.toFixed(4)} · mass on [-1, 1] = ${m.toFixed(6)} · incoming net flux = ${flux.toFixed(6)} / time`;
    }
    for(const el of [mean,variance])el.addEventListener('input',draw);
    time.addEventListener('input',()=>{stop();draw();});
    document.addEventListener('visibilitychange',()=>{if(document.hidden)stop();});
    cur.querySelector('[data-action=reset]').addEventListener('click',()=>{stop();time.value='0';draw();});
    function updateMotionPreference(){
      if(motion.matches)stop();
      play.disabled=motion.matches;
      play.textContent=motion.matches?'Playback off (reduced motion)':timer===null?'Play':'Pause';
    }
    motion.addEventListener('change',updateMotionPreference);
    play.addEventListener('click',()=>{
      if(timer!==null){stop();return;}
      if(+time.value>=4){time.value='0';draw();}
      play.textContent='Pause';
      timer=scheduler.start(stop,()=>{
        time.value=(Math.min(4,Math.round((+time.value+.05)*20)/20)).toFixed(2);
        draw();
        if(+time.value>=4)stop();
      },90);
    });
    updateMotionPreference();
    draw();
  }
  const dual=document.querySelector('#ch20-fig-duality');
  if(dual){
    const svg=dual.querySelector('svg'),out=dual.querySelector('[data-reading]'),time=dual.querySelector('#ch20-dual-time'),freq=dual.querySelector('#ch20-frequency');
    const trap=(f,a=-10,b=10,h=.01)=>{const n=Math.round((b-a)/h);let s=(f(a)+f(b))/2;for(let i=1;i<n;i++)s+=f(a+i*h);return s*h;};
    function draw(){const t=+time.value,k=+freq.value,q0=1,v0=.5,{q,v}=moments(q0,v0,t),r=Math.exp(-t),w=1-Math.exp(-2*t);
      const det=x=>Math.exp(-k*k*w/2)*Math.cos(k*x*r),original=x=>Math.cos(k*x);
      svg.replaceChildren();
      for(const [j,rho,observable,sub] of [[0,x=>gaussian(x,q0,v0),det,'Backward detector Pₜf with initial density'],[1,x=>gaussian(x,q,v),original,'Original detector f with forward density']]){
        const base=70+j*356;
        axes(svg,{y0:base+14,y1:base+155,ymin:0,ymax:.65,subtitle:sub+' · ρ in blue'});
        plot(svg,rho,{y0:base+14,y1:base+155,ymin:0,ymax:.65,color:blue});
        axes(svg,{y0:base+210,y1:base+287,ymin:-1,ymax:1,subtitle:'Detector value · red (separate scale)',midzero:true});
        plot(svg,observable,{y0:base+210,y1:base+287,ymin:-1,ymax:1,color:red});
      }
      const exact=Math.exp(-k*k*v/2)*Math.cos(k*q),left=trap(x=>gaussian(x,q0,v0)*det(x)),right=trap(x=>gaussian(x,q,v)*original(x));
      time.nextElementSibling.textContent=t.toFixed(2);freq.nextElementSibling.textContent=k.toFixed(2);
      out.dataset.exact=fmt(exact);out.dataset.left=fmt(left);out.dataset.right=fmt(right);
      out.textContent=`Exact expectation (both sides) = ${exact.toFixed(6)} · backward quadrature = ${left.toFixed(6)} · forward quadrature = ${right.toFixed(6)} · |difference| = ${Math.abs(left-right).toExponential(2)}`;
    }
    freq.addEventListener('input',draw);
    if (typeof bindFigurePlayback === 'function') {
      bindFigurePlayback(dual,time,draw,{stepsPerTick: 2,interval: 100});
    } else {
      time.addEventListener('input',draw);
      dual.querySelector('[data-action=reset]').addEventListener('click',()=>{time.value='0';draw();});
    }
    draw();
  }
})();
