(() => {
    'use strict';
    const U=window.NWUI, {attach,fa}=window.VCViewer;
    const refs=[
        [['lab-rule','قانون و مرز تصمیم'],['nw-neuron','ساختار نورون']],
        [['lab-reg','رابطهٔ ورودی و پیش‌بینی'],['lab-split','تقسیم داده']],
        [['vc-digit','مسیر رقم در مدل'],['vc-errors','گالری تصمیم‌ها']],
        [['real-coins','ماسک روی تصویر'],['real-pixel','RGB و پیکسل'],['vc-atlas','ابعاد داده در شبکه‌ها']],
        [['lab-gen','توزیع مولد'],['lab-token','نمونه‌گیری توکن']],
        [['lab-latent','درون‌یابی در فضای نهفته']],
        [['lab-rl','مقایسهٔ بازده مسیرها']],
        [['lab-shift','تغییر شرایط داده'],['vc-errors','خطاهای واقعی و اطمینان']],
        [['vc-classroom','مسیر تکمیلی فصل'],['vc-book','منابع اصلی']],
        [['unit-02','مفاهیم ورودی و خروجی']],
        [['vc-book','کتاب و مخزن‌ها']],
        [['vc-predict','تمرین پیش‌بینی و بازخورد'],['vc-two-level','نوت‌بوک دو سطحی']],
        [['nw-notebook','ویرایشگر کارگاه'],['vc-two-level','تمرین‌های پایتون']],
        [['vc-predict','تمرین توضیح نتیجه'],['vc-index','فهرست شکل‌ها']],
    ];

    function anchor(parent,text,id) {
        const a=U.element(parent,'a',text);
        a.href='#'+id;
        return a;
    }

    function figures() {
        const list=document.querySelector('#vc-index ol');
        const units=[...document.querySelectorAll('main section[data-unit]')];
        units.forEach((unit,index)=>{
            const figs=[...unit.querySelectorAll('.lesson-figure')];
            figs.forEach((figure,position)=>{
                const id=figure.id || `fig-u${index+1}-${position+1}`;
                figure.id=id;
                const name='شکل '+fa(index+1)+'٫'+fa(position+1);
                const caption=figure.querySelector(':scope > figcaption');
                const heading=figure.previousElementSibling;
                const topic=heading?.textContent?.trim()||'شکل درسی';
                if(caption){
                    const label=document.createElement('span');
                    label.className='vc-figure-label';
                    label.textContent=name+' · ';
                    caption.prepend(label);
                }
                attach(figure,figure,name+' · '+topic);
                const nav=document.createElement('div');
                nav.className='vc-refs';
                U.element(nav,'span','ارجاع این بخش');
                anchor(nav,name,id);
                for(const [to,label] of refs[index]) if(document.getElementById(to)) anchor(nav,label,to);
                const near=figure.nextElementSibling;
                if(near?.matches('p:not(.vg-context):not(.nw-nav)')) near.after(nav);
                else figure.after(nav);
                anchor(U.element(list,'li'),name+' · '+topic,id);
            });
        });
        document.querySelectorAll('.vc-example').forEach(figure=>{
            const index=Number(figure.dataset.example);
            const heading=figure.previousElementSibling?.querySelector('strong');
            if(heading){
                heading.after(document.createTextNode(' · '));
                anchor(heading.parentElement,'شکل این مثال',figure.id);
            }
            anchor(U.element(list,'li'),'شکل نمونهٔ '+fa(index)+' · '+figure.querySelector('h4').textContent.split(' · ').at(-1),figure.id);
        });
        const labViews=document.querySelectorAll('.nw-article .nw-panel, .pro-equation ~ .topic-visual, .topic-visual, .lab .viz, .pro-pane canvas, .nw-arch-grid figure');
        const level=new Set();
        for(const target of labViews){
            if(level.has(target)) continue;
            level.add(target);
            const holder=target.matches('canvas')?target.parentElement:target;
            const label=holder.closest('[data-experiment],.lab,.pro-pane')?.querySelector('h3,h4')?.textContent||'نمای آزمایشگاه';
            const btn=attach(holder,target,label);
            if(target.matches('canvas,div')) holder.after(btn);
        }
    }

    function twoLevel(host) {
        const notebook=window.VC_DATA.notebook;
        const buttons=U.element(host,'div',null,'vc-actions');
        const editors=new Map();
        U.button(buttons,'دریافت نوت‌بوک با تغییرات فعلی (.ipynb)',()=>{
            const saved={...notebook,cells:notebook.cells.map(cell=>editors.has(cell.id)?{...cell,source:editors.get(cell.id).value}:cell)};
            U.download(JSON.stringify(saved,null,1)+'\n','chapter01_visual_classroom.ipynb','application/x-ipynb+json');
        });
        const options=U.element(host,'div',null,'nw-controls');
        const list=U.element(host,'div',null,'vc-note-shelf');
        const unitCells=[];
        function apply(level) {for(const [target,cellLevel] of unitCells) target.hidden=level!=='all'&&level!==cellLevel;}
        U.select(options,'سطح تمرین',[['all','همهٔ تمرین‌ها'],['مقدماتی','مقدماتی'],['کاوش','کاوش اختیاری']],'all',apply);
        const openFirst={مقدماتی:false,کاوش:false};
        for(const cell of notebook.cells.filter(c=>c.cell_type==='code')){
            const box=U.element(list,'details');
            const {title,level,prompt,expected}=cell.metadata;
            unitCells.push([box,level]);
            U.element(box,'summary',level+' · '+title);
            if(!openFirst[level]){box.open=true;openFirst[level]=true;}
            U.element(box,'p',prompt);
            const expectedBox=U.element(box,'details');
            U.element(expectedBox,'summary','خروجی قابل انتظار');
            U.element(expectedBox,'p',expected);
            const editor=U.element(box,'textarea');
            editor.spellcheck=false; editor.value=cell.source.join('');
            editors.set(cell.id,editor);
            editor.setAttribute('aria-label','کد '+title);
            const links=U.element(box,'div',null,'vc-actions'),out=U.element(box,'pre','آمادهٔ اجرا');
            out.setAttribute('aria-live','polite');
            const run=U.button(links,'اجرای آفلاین',async()=>{
                run.disabled=true; out.textContent='در حال اجرا…';
                try {out.textContent=await window.Chapter01Python.run(editor.value).promise;}
                finally {run.disabled=false;}
            });
            U.button(links,'ارسال نسخهٔ ویرایش‌شده به نوت‌بوک',()=>window.NWNotebook.load(cell.id,editor.value));
        }
    }

    window.addEventListener('DOMContentLoaded',()=>{
        const host=document.getElementById('vc-classroom');
        if(!host) return;
        window.VCExamples.mount();
        const open=window.VCDigits.journey(host.querySelector('#vc-digit'));
        window.VCDigits.errors(host.querySelector('#vc-errors'),open);
        window.VCActivities.activities(host.querySelector('#vc-predict'));
        window.VCActivities.atlas(host.querySelector('#vc-atlas'));
        twoLevel(host.querySelector('#vc-two-level'));
        figures();
        const hero=document.querySelector('.stats .stat');
        if(hero && document.querySelectorAll('[data-experiment]').length===8){
            hero.querySelector('strong').textContent=fa(31);
            hero.querySelector('small').textContent='آزمایشگاه تعاملی · اصلی و تکمیلی';
        }
    });
})();
