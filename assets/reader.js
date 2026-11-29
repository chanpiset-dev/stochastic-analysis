const nav=document.querySelector('#nav');if(matchMedia('(max-width:760px)').matches)nav.open=false;nav.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>{if(matchMedia('(max-width:760px)').matches)nav.open=false}));
const search=document.querySelector('#search'),results=document.querySelector('#search-results');search.addEventListener('input',()=>{results.replaceChildren();const q=search.value.trim().toLowerCase();if(!q)return;for(const hit of BOOK_INDEX.filter(x=>(x.title+' '+x.text).toLowerCase().includes(q)).slice(0,12)){const a=document.createElement('a');a.href='../../'+hit.url;a.textContent=hit.title;results.append(a)}});
MathJax.startup.promise.then(()=>{let chain=Promise.resolve();const render=e=>{if(e.dataset.rendered)return;e.dataset.rendered='1';chain=chain.then(()=>MathJax.typesetPromise([e])).catch(console.error)};const items=[...document.querySelectorAll('main .inline-math,main .display-math')];// Explicitly render visible proof content for complete rendering audits.
window.renderExpandedMath = () => {
    items.filter(element => element.getClientRects().length).forEach(render);
    return chain;
};
const observer=new IntersectionObserver(entries=>entries.forEach(x=>{if(x.isIntersecting){render(x.target);observer.unobserve(x.target)}}),{rootMargin:'300px'});items.forEach(e=>observer.observe(e));document.querySelectorAll('main details').forEach(d=>d.addEventListener('toggle',()=>{if(d.open)d.querySelectorAll('.inline-math,.display-math').forEach(render)}));});
