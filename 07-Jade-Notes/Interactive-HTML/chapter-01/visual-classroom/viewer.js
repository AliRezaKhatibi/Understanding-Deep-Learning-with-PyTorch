(() => {
    'use strict';
    const U=window.NWUI, {clamp}=window.NWMath;
    const fa=x=>new Intl.NumberFormat('fa-IR',{useGrouping:false}).format(x);
    let dialog,openTrigger;

    function createViewer() {
        const d=U.element(document.body,'dialog',null,'vc-viewer');
        d.setAttribute('aria-labelledby','vc-view-title');
        const head=U.element(d,'header'), top=U.element(head,'div',null,'vc-head');
        const title=U.element(top,'strong');
        title.id='vc-view-title';
        U.button(top,'بستن نمای شکل',()=>d.close());
        const tools=U.element(head,'div',null,'vc-actions');
        const scroll=U.element(d,'div',null,'vc-scroll');
        scroll.tabIndex=0;
        scroll.setAttribute('aria-label','شکل بزرگ‌شده');
        const frame=U.element(scroll,'div',null,'vc-frame'), content=U.element(frame,'div',null,'vc-content');
        const footer=U.element(d,'footer','با کلیدهای + و − بزرگ‌نمایی کنید. برای حرکت، شکل را بکشید یا از نوارهای پیمایش استفاده کنید.');
        const zoom=U.slider(tools,'زوم شکل',1,5,.25,1,scale);
        const size=U.slider(tools,'اندازهٔ نوشتهٔ برداری',.75,1.75,.25,1,v=>frame.style.setProperty('--vc-text',v));
        const bg=U.select(tools,'بوم',[['course','تم جزوه'],['paper','کاغذ روشن'],['night','شب']], 'course',v=>frame.dataset.bg=v);
        const grid=U.select(tools,'شبکهٔ راهنما',[['on','نمایش'],['off','پنهان']],'on',v=>frame.dataset.grid=v);
        const label=U.element(tools,'label','رنگ تأکید ');
        const color=U.element(label,'input');
        color.type='color';
        color.value='#4dafaa';
        color.setAttribute('aria-label','رنگ تأکید شکل');
        color.addEventListener('input',()=>{
            frame.style.setProperty('--nw-a',color.value);
            frame.style.setProperty('--jade',color.value);
            for(const line of content.querySelectorAll('svg [data-vc-primary]')) {
                for(const attr of ['stroke','fill']) if(line.hasAttribute('data-vc-'+attr)) line.setAttribute(attr,color.value);
            }
        });
        const pinText=U.element(tools,'input');
        pinText.type='text';
        pinText.maxLength=55;
        pinText.placeholder='متن نشانهٔ تدریس';
        pinText.setAttribute('aria-label','متن نشانهٔ تدریس');
        const pin=U.button(tools,'نشانه‌گذاری',()=>{
            const enabled=scroll.dataset.mode!=='pin';
            scroll.dataset.mode=enabled?'pin':'pan';
            pin.setAttribute('aria-pressed',String(enabled));
            if(enabled) pinText.focus();
        });
        pin.setAttribute('aria-pressed','false');
        U.button(tools,'پاک‌کردن نشانه‌ها',()=>frame.querySelectorAll('.vc-pin').forEach(p=>p.remove()));
        U.button(tools,'بازنشانی نما',reset);

        function scale(value) {
            const anchor=(scroll.scrollLeft+scroll.clientWidth/2)/Math.max(1,frame.offsetWidth);
            frame.style.width=(100*value)+'%';
            const desired=Math.round(anchor*frame.offsetWidth-scroll.clientWidth/2);
            scroll.scrollLeft=Math.max(0,desired);
        }

        function reset() {
            zoom.value='1'; zoom.dispatchEvent(new Event('input'));
            size.value='1'; size.dispatchEvent(new Event('input'));
            bg.value='course'; bg.dispatchEvent(new Event('change'));
            grid.value='on'; grid.dispatchEvent(new Event('change'));
            frame.style.removeProperty('--nw-a'); frame.style.removeProperty('--jade');
            color.value='#4dafaa';
            pinText.value='';
            pin.setAttribute('aria-pressed','false');
            scroll.dataset.mode='pan';
            scroll.scrollLeft=0; scroll.scrollTop=0;
        }

        function setZoom(value) {
            zoom.value=String(clamp(value,1,5));
            zoom.dispatchEvent(new Event('input'));
        }

        d.addEventListener('keydown',e=>{
            if(e.target.matches('input,select,textarea')) return;
            if(['+','=','-','0'].includes(e.key)) {
                e.preventDefault();
                if(e.key==='0') reset();
                else setZoom(Number(zoom.value)+(e.key==='-'?-.25:.25));
            }
        });
        d.addEventListener('close',()=>{
            content.replaceChildren();
            openTrigger?.focus({preventScroll:true});
        });
        scroll.addEventListener('wheel',e=>{
            if(!e.altKey) return;
            e.preventDefault();
            setZoom(Number(zoom.value)+(e.deltaY<0?.25:-.25));
        },{passive:false});

        let start=null;
        scroll.addEventListener('pointerdown',e=>{
            if(e.button!==0 || e.target.closest('a,button')) return;
            if(scroll.dataset.mode==='pin') {
                const r=frame.getBoundingClientRect();
                const x=clamp((e.clientX-r.left)/r.width*100,1,99);
                const y=clamp((e.clientY-r.top)/r.height*100,1,99);
                const note=U.element(frame,'span',pinText.value.trim()||'●', 'vc-pin');
                note.style.left=x+'%'; note.style.top=y+'%';
                return;
            }
            start={id:e.pointerId,x:e.clientX,y:e.clientY,left:scroll.scrollLeft,top:scroll.scrollTop};
            if(e.pointerType==='mouse') scroll.setPointerCapture(e.pointerId);
        });
        scroll.addEventListener('pointermove',e=>{
            if(!start||start.id!==e.pointerId) return;
            scroll.scrollLeft=start.left+start.x-e.clientX;
            scroll.scrollTop=start.top+start.y-e.clientY;
        });
        for(const event of ['pointerup','pointercancel','lostpointercapture']) scroll.addEventListener(event,()=>start=null);
        return {d,title,frame,content,footer,reset};
    }

    function snapshot(source) {
        const copy=source.cloneNode(true);
        const canvases=source.matches('canvas')?[source]:[...source.querySelectorAll('canvas')];
        const targets=copy.matches('canvas')?[copy]:[...copy.querySelectorAll('canvas')];
        canvases.forEach((canvas,i)=>{
            const target=targets[i];
            if(canvas.width && canvas.height) target.getContext('2d').drawImage(canvas,0,0);
        });
        const ids=new Map();
        for(const node of [copy,...copy.querySelectorAll('[id]')]) {
            if(!node.id) continue;
            const key='vc-preview-'+ids.size;
            ids.set(node.id,key);
            node.id=key;
        }
        // Keep local SVG paint servers working while avoiding duplicate DOM IDs.
        for(const node of copy.querySelectorAll('svg *, svg')) {
            for(const attr of [...node.attributes]) {
                let value=attr.value.replace(/url\(#([^\)]+)\)/g,(token,id)=>ids.has(id)?'url(#'+ids.get(id)+')':token);
                if(attr.name.endsWith('href') && ids.has(value.slice(1))) value='#'+ids.get(value.slice(1));
                if(value!==attr.value) node.setAttribute(attr.name,value);
            }
        }
        copy.querySelectorAll('.vc-open, .pro-controls, .vc-actions, button, input, select').forEach(n=>{
            if(n.classList.contains('vc-cell')) {
                const replacement=document.createElement('span'); replacement.className=n.className; replacement.textContent=n.textContent; n.replaceWith(replacement);
            } else n.remove();
        });
        for(const attr of ['stroke','fill']) copy.querySelectorAll('svg ['+attr+'="#65dcc0"]').forEach(n=>{
            n.setAttribute('data-vc-primary','');
            n.setAttribute('data-vc-'+attr,'');
        });
        return copy;
    }

    function open(source,title,trigger) {
        dialog ??= createViewer();
        openTrigger=trigger;
        dialog.title.textContent=title;
        dialog.frame.querySelectorAll('.vc-pin').forEach(p=>p.remove());
        dialog.content.replaceChildren(snapshot(source));
        dialog.d.showModal();
        dialog.reset();
        dialog.footer.textContent='زوم با + و − یا Alt و چرخ ماوس. نشانه‌ها در همین نما روی شکل می‌مانند.';
    }

    function attach(parent,source,title) {
        const btn=U.button(parent,'نمای بزرگ و تنظیمات شکل',event=>open(source,title,event.currentTarget));
        btn.classList.add('vc-open');
        return btn;
    }
    window.VCViewer={attach,fa};
})();
