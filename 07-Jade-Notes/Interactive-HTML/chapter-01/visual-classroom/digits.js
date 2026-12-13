(() => {
    'use strict';
    const U=window.NWUI, M=window.NWMath, {fa}=window.VCViewer;
    const rank=p=>p.map((score,id)=>({score,id})).sort((a,b)=>b.score-a.score);
    const pct=p=>(100*p).toFixed(2)+'%';
    const imageRows=(pixels,side,max=255)=>M.matrix(side,side,(y,x)=>pixels[y*side+x]/max);
    const activationRows=(values,scale)=>M.matrix(values.length/8,8,(y,x)=>values[y*8+x]/scale);
    const models=[['mnist','MNIST · ۲۸×۲۸'],['optdigits','Optdigits · ۳۲×۳۲']];

    function probabilityPanel(parent,title,p,limit) {
        const panel=U.element(parent,'div',null,'vc-series');
        U.element(panel,'h5',title);
        const list=U.element(panel,'ol',null,'vc-prob-list');
        for(const {score,id} of rank(p).slice(0,limit)) {
            const row=U.element(list,'li');
            U.element(row,'b',String(id));
            const meter=U.element(row,'meter');
            meter.min=0; meter.max=1; meter.value=score;
            meter.setAttribute('aria-label','کلاس '+id);
            U.element(row,'span',pct(score));
        }
    }

    function sampleName(sample) {
        return 'رقم '+fa(sample.label)+' · شناسهٔ '+fa(sample.id);
    }

    async function readLocal(file,side) {
        const bitmap=await createImageBitmap(file);
        try {
            const canvas=document.createElement('canvas');
            canvas.width=canvas.height=side;
            const ctx=canvas.getContext('2d',{willReadFrequently:true});
            const scale=Math.min(side/bitmap.width,side/bitmap.height);
            const w=bitmap.width*scale,h=bitmap.height*scale;
            ctx.fillStyle='#000'; ctx.fillRect(0,0,side,side);
            ctx.drawImage(bitmap,(side-w)/2,(side-h)/2,w,h);
            const raw=ctx.getImageData(0,0,side,side).data;
            return M.sequence(side*side,j=>Math.round(.299*raw[j*4]+.587*raw[j*4+1]+.114*raw[j*4+2]));
        } finally {bitmap.close();}
    }

    function journey(host) {
        const controls=U.element(host,'div',null,'nw-controls');
        const status=U.element(host,'p','هدف را از روی تصویر حدس بزنید و دو مسیر را گام‌به‌گام مقایسه کنید.','vc-outcome');
        status.setAttribute('aria-live','polite');
        const stages=U.element(host,'div',null,'vc-actions');
        const display=U.element(host,'div',null,'nw-panel vc-comparison');
        const actions=U.element(host,'div',null,'vc-actions');
        let key='mnist',index=0,stage=0,coverage=0,fill=0,x=14,y=14,limit=3,local=null,invert=false;
        let model,baseline,reference,edited,changed,label,changedCount,adjustment;
        const modelInput=U.select(controls,'مجموعهٔ ارقام',models,key,k=>{
            key=k; index=0; local=null; invert=false; indexInput.disabled=false; upload.value='';
            selectSamples(); resetCenter(); compute(true);
        });
        const indexInput=U.select(controls,'نمونهٔ آزمون',[],'0',i=>{
            index=Number(i); local=null; indexInput.disabled=false; upload.value='';
            invert=false; compute(true);
        });
        const xInput=U.slider(controls,'ستون مرکز پوشاندن',0,27,1,x,v=>{x=v;compute();});
        const yInput=U.slider(controls,'ردیف مرکز پوشاندن',0,27,1,y,v=>{y=v;compute();});
        const area=U.slider(controls,'عرض مربع پوشاندن',0,24,1,coverage,v=>{coverage=v;compute();});
        U.select(controls,'رنگ پوشش',[['0','سیاه'],['128','خاکستری'],['255','سفید']],'0',v=>{fill=Number(v);compute();});
        U.select(controls,'تعداد امتیازها',[['3','سه کلاس برتر'],['10','همهٔ کلاس‌ها']],'3',v=>{limit=Number(v);render();});
        const fileLabel=U.element(controls,'label');
        U.element(fileLabel,'span','تصویر دلخواه · پردازش محلی');
        const upload=U.element(fileLabel,'input');
        upload.type='file'; upload.accept='image/*';
        upload.setAttribute('aria-label','تصویر دلخواه رقم');
        upload.addEventListener('change',async()=>{
            if(!upload.files.length) return;
            const file=upload.files[0], selected=key;
            try {
                const loaded=await readLocal(file,window.PRO_MODELS[selected].side);
                if(key!==selected || upload.files[0]!==file) return;
                local=loaded; invert=false; indexInput.disabled=true; stage=0; compute(true);
            } catch {
                status.textContent='خواندن این تصویر ممکن نشد. یک فایل PNG یا JPEG انتخاب کنید.';
            }
        });
        U.button(actions,'جابه‌جایی روشنی و تیرگی تصویر محلی',()=>{
            if(!local) {status.textContent='ابتدا یک تصویر دلخواه انتخاب کنید.';return;}
            invert=!invert; compute(true);
        });
        U.button(actions,'بازگشت به نمونهٔ آزمون',()=>{
            local=null; invert=false; upload.value=''; indexInput.disabled=false; compute(true);
        });
        U.button(actions,'برداشتن پوشش',()=>{area.value='0';area.dispatchEvent(new Event('input'));});
        U.button(actions,'اجرای همین تصویر و پوشش در پایتون',()=>{
            const template=window.NW_DATA.notebook.cells.find(c=>c.id==='inspection').source.join('').split('# ---\n')[1];
            const before='layers = '+JSON.stringify(model.layers)+'\ndropped = -1\npixel_values = '+JSON.stringify(baseline)+'\n';
            const script=before+template.split('for label, drop in')[0]+
                'original = predict(-1)\npixel_values = '+JSON.stringify(edited)+'\nmodified = predict(-1)\n'+
                'for title, values in (("original", original), ("modified", modified)):\n'+
                '    print(title, sorted(enumerate(values), key=lambda item: -item[1])[:3])\n';
            window.NWNotebook.load('pixel-to-decision',script);
        });
        function selectSamples() {
            indexInput.replaceChildren();
            const sorted=window.PRO_MODELS[key].samples;
            for(const [i,sample] of sorted.entries()) U.element(indexInput,'option',sampleName(sample)).value=String(i);
            indexInput.value=String(index);
        }
        function resetCenter(){
            const side=window.PRO_MODELS[key].side;
            x=y=Math.floor(side/2);
            xInput.max=yInput.max=String(side-1);
            for(const input of [xInput,yInput]) {
                input.value=String(x);
                input.parentElement.querySelector('output').value=input.value;
            }
        }

        function compute(refresh=false){
            model=window.PRO_MODELS[key];
            const sample=model.samples[index],size=model.side;
            if(refresh || !reference) {
                baseline=local?(invert?local.map(v=>255-v):local.slice()):sample.pixels;
                reference=M.forward(model,baseline);
                label=local?null:sample.label;
            }
            const left=M.clamp(x-Math.floor(coverage/2),0,size-coverage);
            const top=M.clamp(y-Math.floor(coverage/2),0,size-coverage);
            edited=baseline.map((pixel,i)=>{
                const row=Math.floor(i/size), col=i%size;
                return row>=top&&row<top+coverage&&col>=left&&col<left+coverage?fill:pixel;
            });
            changedCount=edited.reduce((n,value,i)=>n+(value!==baseline[i]),0);
            changed=changedCount?M.forward(model,edited):reference;
            render();
        }

        function pointCanvas(canvas,focus=false){
            const side=model.side;
            canvas.tabIndex=0;
            canvas.addEventListener('click',event=>{
                const box=canvas.getBoundingClientRect();
                move(Math.floor((event.clientX-box.left)*side/box.width),Math.floor((event.clientY-box.top)*side/box.height));
            });
            canvas.addEventListener('keydown',event=>{
                const dirs={ArrowLeft:[-1,0],ArrowRight:[1,0],ArrowUp:[0,-1],ArrowDown:[0,1]};
                if(!dirs[event.key]) return;
                event.preventDefault();
                move(x+dirs[event.key][0],y+dirs[event.key][1],true);
            });
            function move(col,row,keyboard=false){
                x=M.clamp(col,0,side-1); y=M.clamp(row,0,side-1);
                xInput.value=String(x); yInput.value=String(y);
                xInput.parentElement.querySelector('output').value=xInput.value;
                yInput.parentElement.querySelector('output').value=yInput.value;
                if(!coverage){coverage=6;area.value='6';area.parentElement.querySelector('output').value='6';}
                adjustment=keyboard;
                compute();
            }
            if(focus) canvas.focus({preventScroll:true});
        }
        const stepTitles=['ورودی پیکسلی','لایهٔ اول · ۶۴ واحد','لایهٔ دوم · ۳۲ واحد','احتمال کلاس‌ها'];
        const stageButtons=stepTitles.map((name,i)=>U.button(stages,name,()=>{stage=i;render();}));
        function render() {
            const original=rank(reference.probabilities)[0], next=rank(changed.probabilities)[0];
            const baseLabel=label===null?'تصویر محلی · بدون برچسب آزمون':('برچسب آزمون '+fa(label));
            status.replaceChildren(baseLabel+' · تصمیم اولیه '+fa(original.id)+' (');
            U.element(status,'bdi',pct(original.score)).dir='ltr';
            status.append(') · تصمیم بعد '+fa(next.id)+' (');
            U.element(status,'bdi',pct(next.score)).dir='ltr';
            status.append(')');
            display.replaceChildren();
            stageButtons.forEach((b,i)=>b.setAttribute('aria-pressed',String(i===stage)));
            if(stage===0){
                const pair=U.element(display,'div',null,'vc-pair');
                U.heat(pair,imageRows(baseline,model.side),'ورودی اولیه');
                pointCanvas(U.heat(pair,imageRows(edited,model.side),'ورودی پوشانده‌شده · کلیک یا کلید جهت'),adjustment);
                adjustment=false;
                U.element(display,'p','پیکسل‌های واقعاً تغییرکرده: '+fa(changedCount),'vc-caption');
            } else if(stage===1 || stage===2) {
                const a=reference.layers[stage-1].values,b=changed.layers[stage-1].values;
                const scale=Math.max(.001,...a,...b);
                const pair=U.element(display,'div',null,'vc-pair');
                U.heat(pair,activationRows(a,scale),'فعال‌سازی اولیه');
                U.heat(pair,activationRows(b,scale),'فعال‌سازی بعد از پوشش');
                U.element(display,'p','چیدمان خانه‌ها نمایشی است. هر دو تصویر از مقیاس مشترک صفر تا '+M.format(scale)+' استفاده می‌کنند.','vc-caption');
            } else {
                const pair=U.element(display,'div',null,'vc-scores');
                probabilityPanel(pair,'قبل',reference.probabilities,limit);
                probabilityPanel(pair,'بعد',changed.probabilities,limit);
                U.element(display,'p','نرم‌ماکس امتیاز نسبی مدل را نشان می‌دهد. تغییر این اعداد اثر مداخلهٔ آزمایشی را نشان می‌دهد.','vc-caption');
            }
        }
        window.VCViewer.attach(host,display,'یک رقم، از پیکسل تا تصمیم');
        selectSamples(); resetCenter(); compute(true);
        return (modelKey,sampleIndex)=>{
            modelInput.value=modelKey; modelInput.dispatchEvent(new Event('change'));
            indexInput.value=String(sampleIndex); indexInput.dispatchEvent(new Event('change'));
            area.value='0'; area.dispatchEvent(new Event('input'));
            stage=0; render();
        };
    }

    function errors(host,openExample) {
        const controls=U.element(host,'div',null,'nw-controls'), cards=U.element(host,'div',null,'vc-grid');
        const count=U.element(host,'p',null,'vc-caption');
        count.setAttribute('aria-live','polite');
        host.insertBefore(count,cards);
        let key='optdigits',filter='wrong',threshold=.8;
        U.select(controls,'مدل گالری خطا',models,key,v=>{key=v;render();});
        U.select(controls,'نوع پیش‌بینی',[['wrong','همهٔ خطاهای قابل مرور'],['confident','خطا با اطمینان بالا'],['right','پیش‌بینی درست']],filter,v=>{filter=v;render();});
        U.slider(controls,'آستانهٔ اطمینان برای خطا (%)',50,99,1,80,v=>{threshold=v/100;render();});
        const catalog=Object.fromEntries(Object.entries(window.PRO_MODELS).map(([name,model])=>[
            name,model.samples.map((sample,index)=>{
                const p=M.softmax(sample.logits),top=rank(p)[0];
                return {sample,index,p,top,correct:sample.label===top.id};
            }).sort((a,b)=>b.top.score-a.top.score),
        ]));
        function render(){
            cards.replaceChildren();
            const selected=catalog[key].filter(({correct,top})=>filter==='right'?correct:(!correct&&(filter==='wrong'||top.score>=threshold)));
            const shown=selected.slice(0,12);
            count.textContent='نمایش '+fa(shown.length)+' از '+fa(selected.length)+' نمونهٔ منطبق، در میان '+fa(catalog[key].length)+' نمونهٔ قابل مرور.';
            if(!shown.length) U.element(cards,'p','در نمونه‌های قابل مرور، موردی با این آستانه پیدا نشد.');
            for(const {sample,index,p,top} of shown){
                const card=U.element(cards,'article',null,'vc-error'), side=window.PRO_MODELS[key].side;
                U.element(card,'h4','مرجع '+fa(sample.label)+' · تصمیم '+fa(top.id));
                const panel=U.element(card,'div',null,'nw-panel');
                U.heat(panel,imageRows(sample.pixels,side),'شناسهٔ آزمون '+fa(sample.id));
                probabilityPanel(card,'سه کلاس برتر',p,3);
                const link=U.element(card,'a','دنبال کردن این رقم در شبکه');
                link.href='#vc-digit';
                link.addEventListener('click',()=>openExample(key,index));
            }
        }
        render();
    }

    window.VCDigits={journey,errors};
})();
