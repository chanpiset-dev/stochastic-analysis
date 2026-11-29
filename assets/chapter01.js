document.addEventListener('DOMContentLoaded',()=>{
const by=id=>document.getElementById(id);
function rect(x,y,w,h,fill){return '<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" fill="'+fill+'"/>'}
function bind(id,draw){const e=by(id);if(!e)return;const v=document.createElement('output');v.className='parameter-value';v.setAttribute('for',id);const l=document.querySelector('label[for="'+id+'"]');const row=document.createElement('div');row.className='figure-control';e.before(row);if(l)row.append(l);row.append(e,v);const update=()=>{let n=Number(e.value);v.textContent=id==='blocks'?2**n:id==='pushforward-threshold'?(n/100).toFixed(2):n;draw(n)};e.addEventListener('input',update);e.addEventListener('change',update);update()}
function label(x,y,s){return '<text x="'+x+'" y="'+y+'" font-size="10" fill="#26343d">'+s+'</text>'}function ticks(y){return [0,.25,.5,.75,1].map(t=>label(10+294*t,y,t)).join('')}
bind('blocks',level=>{let k=2**level,chosen=new Set([0]),p=by('partition');p.replaceChildren();const refresh=()=>{let selected=[];for(let i=0;i<k;i++){p.children[i].setAttribute('aria-pressed',chosen.has(i));if(chosen.has(i))for(let j=0;j<8/k;j++)selected.push(i*8/k+j+1)}by('selected-event').textContent='Selected set: {'+selected.join(', ')+'}'};for(let i=0;i<k;i++){let b=document.createElement('button');b.type='button';b.textContent=Array.from({length:8/k},(_,j)=>i*8/k+j+1).join(' · ');b.setAttribute('aria-label','Block '+(i+1)+': '+b.textContent);b.onclick=()=>{chosen.has(i)?chosen.delete(i):chosen.add(i);refresh()};p.append(b)}by('block-count').textContent=2**k+' measurable events';refresh()});
bind('continuity',n=>{let a=1-1/(n+1),b=1/n;by('continuity-plot').innerHTML=label(10,12,'Increasing interval: '+a.toFixed(3))+rect(10,20,300,14,'#ddd')+rect(10,20,300*a,14,'#236b9b')+label(10,76,'Decreasing interval: '+b.toFixed(3))+rect(10,84,300,14,'#ddd')+rect(10,84,300*b,14,'#a7482a')+ticks(48)+ticks(112);by('continuity-value').textContent='Increasing: '+a.toFixed(3)+'; decreasing: '+b.toFixed(3)});
bind('cantor',n=>{let a=[0],w=1;for(let i=0;i<n;i++){w/=3;a=a.flatMap(x=>[x,x+2*w])}by('cantor-plot').innerHTML=a.map(x=>rect(10+300*x,10,300*w,15,'#236b9b')).join('');by('cantor-value').textContent=a.length+' intervals; total length '+(2/3)**n});
bind('threshold', threshold => {
    const edge = Math.sqrt(threshold);
    const highlight = threshold === 0
        ? '<circle cx="160" cy="27" r="4" fill="#236b9b"/>'
        : rect(160 - 150 * edge, 17, 300 * edge, 20, '#236b9b');
    by('preimage').innerHTML = rect(10, 25, 300, 4, '#aaa') + highlight;
    by('threshold-value').textContent =
        'Preimage: [' + (-edge).toFixed(3) + ', ' + edge.toFixed(3) + ']';
});
bind('dyadic',n=>{
 const k=2**n,X=x=>48+272*x,Y=y=>200-174*y,blue='#236b9b';
 let shade='',segments='',markers='';
 const circle=(x,y,closed)=>'<circle class="step-endpoint '+(closed?'included':'excluded')+'" cx="'+x+'" cy="'+y+'" r="'+Math.min(2.8,Math.max(.65,18/k))+'" fill="'+(closed?blue:'#fcfcfb')+'" stroke="'+blue+'" stroke-width="1"/>';
 for(let j=0;j<k;j++){
  const a=X(Math.sqrt(j/k)),b=X(Math.sqrt((j+1)/k)),y=Y(j/k);
  shade+=rect(a,y,b-a,200-y,'url(#dyadic-fade)');
  segments+='<line class="step-segment" x1="'+a+'" x2="'+b+'" y1="'+y+'" y2="'+y+'" stroke="'+blue+'" stroke-width="1.8"/>';
  markers+=circle(a,y,true)+circle(b,y,false);
 }
 let curve=Array.from({length:101},(_,i)=>X(i/100)+','+Y((i/100)**2)).join(' ');
 let axes='<path d="M48 20 V200 H325" stroke="#26343d" fill="none"/>';
 for(let t of [0,.25,.5,.75,1])axes+='<line x1="48" x2="320" y1="'+Y(t)+'" y2="'+Y(t)+'" stroke="#26343d" opacity=".08"/><text x="40" y="'+(Y(t)+3)+'" text-anchor="end" font-size="10" fill="#26343d">'+t+'</text><text x="'+X(t)+'" y="216" text-anchor="middle" font-size="10" fill="#26343d">'+t+'</text>';
 by('simple-plot').innerHTML='<defs><linearGradient id="dyadic-fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="'+blue+'" stop-opacity=".16"/><stop offset="100%" stop-color="'+blue+'" stop-opacity=".015"/></linearGradient></defs>'+axes+shade+'<polyline points="'+curve+'" fill="none" stroke="#a7482a" stroke-width="2"/>'+segments+markers+circle(X(1),Y(1),true)+label(325,230,'x')+label(4,12,'Value');
 by('dyadic-value').textContent='Pointwise error is less than '+1/k+'; supremum error equals '+1/k+'. Endpoint value is exact.';
});
bind('rationals',n=>{by('rationals-plot').innerHTML=rect(10,49,300,2,'#aaa')+Array.from({length:n+1},(_,i)=>'<circle cx="'+(10+300*i/n)+'" cy="50" r="3" fill="#236b9b"/>').join('');by('rationals-value').textContent=(n+1)+' rational grid points; finite sets have measure zero'});
bind('extension-step',n=>{let names=['Box volume','Premeasure','Outer measure','Complete measure'];by('extension-step-plot').innerHTML=names.map((s,i)=>rect(5+i*79,20,74,42,i<n?'#8ebbd2':'#ddd')+'<text x="'+(42+i*79)+'" y="45" text-anchor="middle" font-size="9" fill="#26343d">'+s+'</text>').join('');by('extension-step-value').textContent=names[n-1]});
bind('pushforward-threshold',n=>{let y=n/100,x=Math.sqrt(y);by('pushforward-threshold-plot').innerHTML=label(10,14,'Input probability: '+x.toFixed(4))+rect(10,22,300,14,'#ddd')+rect(10,22,300*x,14,'#236b9b')+ticks(50)+label(10,90,'Output threshold: '+y.toFixed(2))+rect(10,98,300,14,'#ddd')+rect(10,98,300*y,14,'#a7482a')+ticks(126)+'<path d="M'+(10+300*x)+' 38 L'+(10+300*y)+' 96" stroke="#64748b" stroke-dasharray="3 3" fill="none"/>';by('pushforward-threshold-value').textContent='Threshold '+y.toFixed(2)+'; probability '+x.toFixed(4)});
});