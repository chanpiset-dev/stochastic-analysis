const nav=document.querySelector('#nav');if(matchMedia('(max-width:760px)').matches)nav.open=false;nav.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>{if(matchMedia('(max-width:760px)').matches)nav.open=false}));
const search=document.querySelector('#search'),results=document.querySelector('#search-results');search.addEventListener('input',()=>{results.replaceChildren();const q=search.value.trim().toLowerCase();if(!q)return;for(const hit of BOOK_INDEX.filter(x=>(x.title+' '+x.text).toLowerCase().includes(q)).slice(0,12)){const a=document.createElement('a');a.href='../../'+hit.url;a.textContent=hit.title;results.append(a)}});
MathJax.startup.promise.then(() => {
    const main = document.querySelector('main');
    const markedMath = '.inline-math, .display-math, .math-block';
    const delimiters = /\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\]/g;

    // Older sections contain explicit TeX delimiters in ordinary text nodes.
    const walker = document.createTreeWalker(main, NodeFilter.SHOW_TEXT, {
        acceptNode(text) {
            if (text.parentElement.closest(markedMath + ', script, style, code, pre, svg')) {
                return NodeFilter.FILTER_REJECT;
            }
            return text.data.includes('\\(') || text.data.includes('\\[')
                ? NodeFilter.FILTER_ACCEPT : NodeFilter.FILTER_REJECT;
        }
    });
    const textNodes = [];
    for (let text = walker.nextNode(); text; text = walker.nextNode()) {
        textNodes.push(text);
    }
    for (const text of textNodes) {
        const matches = Array.from(text.data.matchAll(delimiters));
        if (matches.length === 0) continue;
        const fragment = document.createDocumentFragment();
        let offset = 0;
        for (const match of matches) {
            fragment.append(text.data.slice(offset, match.index));
            const math = document.createElement('span');
            math.className = match[0].startsWith('\\(') ? 'inline-math' : 'display-math';
            math.textContent = match[0];
            fragment.append(math);
            offset = match.index + match[0].length;
        }
        fragment.append(text.data.slice(offset));
        text.replaceWith(fragment);
    }

    let chain = Promise.resolve();
    function render(items) {
        const pending = items.filter(item => !item.dataset.rendered);
        for (const item of pending) item.dataset.rendered = '1';
        if (pending.length) {
            chain = chain.then(() => MathJax.typesetPromise(pending)).catch(console.error);
        }
        return chain;
    }

    const items = Array.from(main.querySelectorAll(markedMath));
    window.renderExpandedMath = () => render(items.filter(item => item.getClientRects().length));
    const observer = new IntersectionObserver(entries => {
        const visible = entries.filter(entry => entry.isIntersecting).map(entry => entry.target);
        for (const item of visible) observer.unobserve(item);
        render(visible);
    }, {rootMargin: '300px'});
    for (const item of items) observer.observe(item);
    for (const disclosure of main.querySelectorAll('details')) {
        disclosure.addEventListener('toggle', () => {
            if (disclosure.open) {
                render(Array.from(disclosure.querySelectorAll(markedMath))
                    .filter(item => item.getClientRects().length));
            }
        });
    }
});
