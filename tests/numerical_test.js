'use strict';
// Evaluate the actual RNG helpers from the shipped laboratory script.
const fs=require('fs'),vm=require('vm'),assert=require('assert');
const src=fs.readFileSync(__dirname+'/../assets/scientific.js','utf8');
const ctx={};vm.createContext(ctx);vm.runInContext(src,ctx);
const {rng,normal}=ctx;const results=[];
function check(name,actual,expected,tolerance){const pass=Math.abs(actual-expected)<=tolerance;results.push({name,actual,expected,tolerance,pass});}
for(const D of [.2,.5,1])for(const t of [.1,1,4]){let mass=0,m2=0;const v=2*D*t,dx=Math.sqrt(v)/100;for(let i=-1000;i<=1000;i++){let x=i*dx,p=Math.exp(-x*x/(2*v))/Math.sqrt(2*Math.PI*v);mass+=p*dx;m2+=x*x*p*dx}check(`kernel mass D=${D} t=${t}`,mass,1,1e-10);check(`kernel moment D=${D} t=${t}`,m2,v,1e-9)}
for(const t of [.1,1,4]){let mass=0;for(let i=-1200;i<=1200;i++){let x=i*.02,q=0;for(let j=0;j<240;j++){let y=-1+(j+.5)/120;q+=Math.max(0,1-Math.abs(y))*Math.exp(-((x-y)**2)/(2*t))/Math.sqrt(2*Math.PI*t)/120}mass+=q*.02}check(`triangle mass t=${t}`,mass,1,1e-9)}
for(const t of [0,.1,1,4]){const D=.5,N=1000,r=rng(42);let ms=0;for(let i=0;i<N;i++){let x=0,y=0;for(let j=0;j<40;j++){let a=normal(r),b=normal(r);if(j<Math.round(t*10)){x+=Math.sqrt(2*D*.1)*a;y+=Math.sqrt(2*D*.1)*b}}ms+=x*x+y*y}check(`particle MSD t=${t}`,ms/N,4*D*t,5*Math.sqrt(16*D*D*t*t/N))}
for(const N of [50,200,1000]){let mse=0,mean=0;const t=1,x=1,exact=Math.exp(-x*x/(2*(1+t)))/Math.sqrt(1+t),variance=Math.exp(-x*x/(1+2*t))/Math.sqrt(1+2*t)-exact*exact;const r=rng(913);for(let b=0;b<1000;b++){let sum=0;for(let i=0;i<N;i++)sum+=Math.exp(-.5*(x+Math.sqrt(t)*normal(r))**2);let err=sum/N-exact;mean+=err;mse+=err*err}check(`MC bias N=${N}`,mean/1000,0,5*Math.sqrt(variance/N/1000));check(`MC MSE N=${N}`,mse/1000,variance/N,.2*variance/N)}
fs.writeFileSync(__dirname+'/numerical-results.json',JSON.stringify(results,null,2));console.log(`${results.filter(r=>r.pass).length}/${results.length} checks passed`);assert(results.every(r=>r.pass));
