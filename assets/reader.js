const nav=document.querySelector('#nav');if(matchMedia('(max-width:760px)').matches)nav.open=false;nav.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>{if(matchMedia('(max-width:760px)').matches)nav.open=false}));
const search=document.querySelector('#search'),results=document.querySelector('#search-results');search.addEventListener('input',()=>{results.replaceChildren();const q=search.value.trim().toLowerCase();if(!q)return;for(const hit of BOOK_INDEX.filter(x=>(x.title+' '+x.text).toLowerCase().includes(q)).slice(0,12)){const a=document.createElement('a');a.href='../../'+hit.url;a.textContent=hit.title;results.append(a)}});
MathJax.startup.promise.then(() => {
    const main = document.querySelector('main');
    const markedMath = '.inline-math, .display-math, .math-block';
    const delimiters = /\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\]/g;

    const skipped = markedMath + ', script, style, code, pre, svg, mjx-container';

    function wrapText(text) {
        if (!text.parentElement || text.parentElement.closest(skipped)) return;
        const matches = Array.from(text.data.matchAll(delimiters));
        if (!matches.length) return;

        const fragment = document.createDocumentFragment();
        let offset = 0;
        for (const match of matches) {
            fragment.append(text.data.slice(offset, match.index));
            const math = document.createElement('span');
            const inline = match[0].startsWith('\\(');
            math.className = inline ? 'inline-math' : 'display-math';
            if (!inline) math.tabIndex = 0;
            math.textContent = match[0];
            fragment.append(math);
            offset = match.index + match[0].length;
        }
        fragment.append(text.data.slice(offset));
        text.replaceWith(fragment);
    }

    function isVisible(item) {
        const closed = item.closest('details:not([open])');
        if (closed && !closed.querySelector(':scope > summary')?.contains(item)) return false;
        return item.getClientRects().length > 0;
    }

    let chain = Promise.resolve();
    const queued = new WeakSet();
    function render(items) {
        const pending = items.filter(item => !item.dataset.rendered && !queued.has(item));
        if (!pending.length) return chain;
        for (const item of pending) queued.add(item);
        chain = chain.then(async () => {
            const visible = pending.filter(item => main.contains(item) && isVisible(item));
            try {
                if (visible.length) await MathJax.typesetPromise(visible);
                for (const item of visible) {
                    if (!item.querySelector('mjx-container')) continue;
                    item.dataset.rendered = '1';
                    observer.unobserve(item);
                }
            } catch (error) {
                console.error(error);
            } finally {
                for (const item of pending) queued.delete(item);
            }
        });
        return chain;
    }

    const observer = new IntersectionObserver(entries => {
        render(entries.filter(entry => entry.isIntersecting).map(entry => entry.target));
    }, {rootMargin: '300px'});

    function register(node) {
        if (!main.contains(node)) return;
        if (node.nodeType === Node.TEXT_NODE) {
            wrapText(node);
            return;
        }
        if (node.nodeType !== Node.ELEMENT_NODE) return;

        const parentMath = node.closest(skipped);
        if (parentMath) {
            if (parentMath === node && node.matches(markedMath) && !node.dataset.rendered) {
                observer.observe(node);
            }
            return;
        }

        // Snapshot the text nodes before replacing delimiters in ordinary prose.
        const walker = document.createTreeWalker(node, NodeFilter.SHOW_TEXT);
        const textNodes = [];
        for (let text = walker.nextNode(); text; text = walker.nextNode()) {
            if (text.data.includes('\\(') || text.data.includes('\\[')) textNodes.push(text);
        }
        for (const text of textNodes) wrapText(text);
        for (const item of node.querySelectorAll(markedMath)) {
            if (!item.dataset.rendered && !item.parentElement.closest(skipped)) observer.observe(item);
        }
    }

    window.renderExpandedMath = () => render(Array.from(main.querySelectorAll(markedMath))
        .filter(isVisible));
    main.addEventListener('toggle', event => {
        if (event.target.matches('details[open]')) {
            render(Array.from(event.target.querySelectorAll(markedMath))
                .filter(isVisible));
        }
    }, true);

    register(main);
    new MutationObserver(records => {
        for (const record of records) {
            if (record.type === 'characterData') register(record.target);
            for (const node of record.addedNodes) register(node);
        }
    }).observe(main, {childList: true, subtree: true, characterData: true});
});
