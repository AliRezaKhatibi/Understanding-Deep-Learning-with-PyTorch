(() => {
    'use strict';
    const U=window.NWUI;
    const groups=[
        ['all','همهٔ نمونه‌ها'],['photo','عکس و ریزنگاره'],['fashion','Fashion-MNIST'],
        ['digits8','ارقام ۸×۸'],['mnist','MNIST · ۲۸×۲۸'],['optdigits','Optdigits · ۳۲×۳۲'],
    ];

    function palette() {
        const input=document.getElementById('nw-palette'),previous=document.getElementById('theme');
        const key='chapter01-workshop-palette';
        function apply(name) {
            input.value=name;
            if(name==='jade') delete document.body.dataset.palette;
            else document.body.dataset.palette=name;
            try {localStorage.setItem(key,name);} catch {}
        }
        try {
            const saved=localStorage.getItem(key);
            if([...input.options].some(o=>o.value===saved)) apply(saved);
        } catch {}
        input.addEventListener('change',()=>apply(input.value));
        previous.addEventListener('click',()=>apply('jade'));
    }

    function catalog(root) {
        const filter=U.element(root,'div',null,'nw-filter');
        const cards=U.element(root,'div',null,'nw-catalog');
        const pagination=U.element(root,'div',null,'nw-chip-row');
        const count=U.element(root,'p',null,'nw-caption');
        count.setAttribute('aria-live','polite');
        const items=window.NW_DATA.assets,perPage=24;
        let group='all',page=0;
        const buttons=groups.map(([id,text])=>[id,U.button(filter,text,()=>{group=id;page=0;draw();})]);
        const back=U.button(pagination,'صفحهٔ قبل',()=>{page--;draw();});
        const next=U.button(pagination,'صفحهٔ بعد',()=>{page++;draw();});
        function draw() {
            const selected=group==='all'?items:items.filter(i=>i.group===group);
            const first=page*perPage, pages=Math.ceil(selected.length/perPage);
            buttons.forEach(([id,b])=>b.setAttribute('aria-pressed',String(id===group)));
            cards.replaceChildren();
            for(const item of selected.slice(first,first+perPage)) {
                const f=U.element(cards,'figure');
                const image=U.element(f,'img');
                image.src=item.url;
                image.alt=item.name;
                image.loading='lazy';
                image.width=item.width;
                image.height=item.height;
                image.classList.toggle('nw-pixel',item.pixel);
                const label=U.element(f,'figcaption');
                U.element(label,'b',item.name);
                U.element(label,'div',item.width+' × '+item.height+(item.index===null?'':' · نمونهٔ '+item.index));
                U.element(label,'a',item.credit).href=item.source;
            }
            count.textContent=`صفحهٔ ${page+1} از ${pages} · ${selected.length} نمونه`;
            back.disabled=page===0;
            next.disabled=page+1===pages;
        }
        draw();
    }

    window.addEventListener('DOMContentLoaded',()=>{
        const root=document.getElementById('neural-workshop');
        if(!root) return;
        palette();
        window.NWNotebook.mount(root);
        window.NWLabs.mount(root);
        catalog(root.querySelector('#nw-dataset'));
    });
})();
