(() => {
    'use strict';
    const U=window.NWUI, {fa}=window.VCViewer;

    const exercises=[
        {
            target:'nw-boundary', title:'مرز تصمیم پرسپترون',
            question:'دو وزن ثابت‌اند. اگر بایاس از صفر به −۱٫۵ برسد، برای این نمونه‌ها تعداد پاسخ درست چه تغییری می‌کند؟',
            start:[['وزن افقی',1],['وزن عمودی',.35],['بایاس مرز',0]],
            changed:[['بایاس مرز',-1.5]], index:0, common:'تعداد پاسخ درست',
            choices:['کم می‌شود','ثابت می‌ماند','زیاد می‌شود'], correct:0,
            why:'در هر دو مرحله z=w₁x₁+w₂x₂+b است. بایاس منفی، امتیاز هر نمونه را به همان اندازه کم می‌کند. در این مثال بخشی از مثبت‌ها زیر آستانه می‌روند.',
        },
        {
            target:'nw-xor', title:'مسئلهٔ XOR',
            question:'برای چهار ورودی XOR، اگر قاعدهٔ OR را با شبکهٔ دو ReLU جایگزین کنیم، چند پاسخ با هدف تطبیق خواهد داشت؟',
            start:[['مدل XOR','linear'],['وزن مسیر دوم ReLU',2]],
            changed:[['مدل XOR','hidden']], index:0, common:'تطابق با هدف XOR',
            choices:['دو از چهار','سه از چهار','چهار از چهار'], correct:2,
            why:'مسیر دوم هنگام (۱،۱) مقدار خروجی را به صفر برمی‌گرداند. در دو حالت تک‌ورودی، پاسخ یک باقی می‌ماند.',
        },
        {
            target:'nw-convolution', title:'کانولوشن و گام',
            question:'تصویر ۲۸×۲۸ است و کرنل ۳×۳ با حاشیهٔ صفرِ یک‌پیکسلی حرکت می‌کند. وقتی گام از ۱ به ۲ برسد، ابعاد خروجی چه می‌شود؟',
            start:[['نمونهٔ ورودی',0],['نوع کرنل','identity'],['گام کرنل',1],['حاشیهٔ صفر',1]],
            changed:[['گام کرنل',2]], index:0, common:'ارتفاع خروجی',
            choices:['۲۸×۲۸','۱۳×۱۳','۱۴×۱۴'], correct:2,
            why:'با یک پیکسل حاشیه، طول مؤثر ۳۰ است. برای کرنل ۳ و گام ۲، floor((۳۰−۳)/۲)+۱ برابر ۱۴ است.',
        },
    ];

    function activities(host) {
        for(const [i,exercise] of exercises.entries()){
            const card=U.element(host,'article',null,'vc-predict');
            U.element(card,'h4',exercise.title);
            U.element(card,'p',exercise.question);
            const link=U.element(card,'a','کنترل‌های آزمایشگاه اصلی');
            link.href='#'+exercise.target;
            const form=U.element(card,'div',null,'nw-controls');
            const selection=U.select(form,'حدس من · '+exercise.title,
                [['','انتخاب پاسخ'],...exercise.choices.map((text,j)=>[String(j),text])],'',()=>{});
            const actions=U.element(card,'div',null,'vc-actions'), before=U.element(card,'p',null,'vc-caption');
            const result=U.element(card,'div',null,'nw-panel');
            const response=U.element(card,'p',null,'vc-outcome');
            const reflection=U.element(card,'textarea');
            reflection.placeholder='پس از اجرا، علت تفاوت را در یک جمله بنویسید.';
            reflection.setAttribute('aria-label','توضیح من · '+exercise.title);
            const key='chapter01-vc-reflection-'+i;
            try {reflection.value=localStorage.getItem(key)||'';} catch {}
            reflection.addEventListener('input',()=>{try{localStorage.setItem(key,reflection.value);}catch{}});
            response.setAttribute('aria-live','polite');
            reflection.hidden=true;
            const lab=document.getElementById(exercise.target);
            function configure(values) {
                for(const [name,value] of values){
                    const item=[...lab.querySelectorAll('input,select')].find(input=>input.getAttribute('aria-label')===name);
                    item.value=String(value);
                    item.dispatchEvent(new Event(item.matches('select')?'change':'input',{bubbles:true}));
                }
                return lab.querySelectorAll('.nw-metrics strong')[exercise.index].textContent;
            }
            const shell=()=>U.strip(result,[['قبل','پس از ثبت حدس'],['بعد','پس از اجرای تغییر']]);
            shell();
            U.button(actions,'ثبت حدس و اجرای مقایسه',()=>{
                if(selection.value==='') {response.textContent='ابتدا یک پاسخ از فهرست انتخاب کنید.';selection.focus();return;}
                const guess=Number(selection.value), initial=configure(exercise.start), changed=configure(exercise.changed);
                before.textContent='حدس ثبت‌شده: '+exercise.choices[guess];
                result.replaceChildren();
                U.strip(result,[['قبل',initial],['بعد',changed]]);
                const a=Number.parseFloat(initial),b=Number.parseFloat(changed);
                if(Number.isFinite(a)&&Number.isFinite(b)) U.bars(result,[['قبل',a,U.colors[1]],['بعد',b]],0,Math.max(a,b)+1,exercise.common);
                response.textContent=(guess===exercise.correct?'حدس شما با نتیجه سازگار است. ':'نتیجه با حدس شما فرق دارد. ')+exercise.why;
                reflection.hidden=false;
            });
            U.button(actions,'شروع دوباره',()=>{
                selection.value='';
                before.textContent=''; response.textContent='';
                reflection.hidden=true;
                result.replaceChildren(); shell();
            });
            window.VCViewer.attach(card,result,exercise.title+' · قبل و بعد');
        }
    }

    const architectures=[
        {
            id:'mlp', name:'MLP ارقام', inputs:[['28','رقم MNIST · ۲۸×۲۸'],['32','رقم Optdigits · ۳۲×۳۲']],
            source:'#vc-digit', sourceLabel:'مدل آموزش‌دیدهٔ همین جزوه',
            layers:n=>[
                ['پیکسل',`1 × ${n} × ${n}`,'یک کانال شدت در خانه‌های تصویر ذخیره می‌شود.'],
                ['تخت‌سازی',String(n*n),'محورهای مکانی در یک بردار پشت‌سرهم قرار می‌گیرند.'],
                ['Dense + ReLU','64','هر واحد همهٔ ورودی‌های بردار را می‌بیند.'],
                ['Dense + ReLU','32','بردار ۶۴تایی به بردار ۳۲تایی تبدیل می‌شود.'],
                ['لاجیت کلاس','10','ده امتیاز خام برای رقم‌ها تولید می‌شود.'],
            ],
        },
        {
            id:'cnn', name:'CNN · LeNet‑5',inputs:[['32','۱ × ۳۲ × ۳۲ · مقاله']],
            source:'https://yann.lecun.com/exdb/publis/pdf/lecun-01a.pdf',sourceLabel:'شکل ۲ مقالهٔ LeNet‑5',
            layers:()=>[
                ['ورودی','1 × 32 × 32','تصویر خاکستری.'],
                ['کانولوشن C1','6 × 28 × 28','کرنل ۵×۵ بدون حاشیه، شش نقشهٔ ویژگی می‌سازد.'],
                ['زیرنمونه‌گیری S2','6 × 14 × 14','ابعاد مکانی نصف می‌شوند.'],
                ['کانولوشن C3','16 × 10 × 10','کانال‌ها بیشتر و نقشه‌ها کوچک‌تر می‌شوند.'],
                ['زیرنمونه‌گیری S4','16 × 5 × 5','این مرحله بار دیگر اندازهٔ مکانی را نصف می‌کند.'],
                ['C5 و F6','120 → 84','این دو مرحله بردار ویژگی را برای تصمیم آماده می‌کنند.'],
                ['خروجی تاریخی','10','مدل اصلی مقاله از واحدهای شعاعی استفاده می‌کند.'],
            ],
        },
        {
            id:'unet', name:'U‑Net آموزشی',inputs:[['64','مثال آموزشی ۶۴×۶۴'],['128','مثال آموزشی ۱۲۸×۱۲۸']],
            source:'https://arxiv.org/abs/1505.04597',sourceLabel:'ایدهٔ مسیرهای میان‌بر در مقالهٔ U‑Net',
            layers:n=>[
                ['ورودی',`1 × ${n} × ${n}`,'این مثال آموزشی اندازه‌های مشخص دارد و از کانولوشن هم‌اندازه استفاده می‌کند.'],
                ['رمزگذار',`32 × ${n} × ${n}`,'ویژگی‌های ظریف برای اتصال میان‌بر ذخیره می‌شوند.'],
                ['گلوگاه',`64 × ${n/2} × ${n/2}`,'تجمیع، عرض و ارتفاع را نصف می‌کند.'],
                ['گسترش',`32 × ${n} × ${n}`,'بالانمونه‌گیری نقشه را به اندازهٔ قبلی برمی‌گرداند.'],
                ['الحاق میان‌بر',`64 × ${n} × ${n}`,'۳۲ کانال گسترش با ۳۲ کانال رمزگذار روی محور کانال پیوند می‌خورند.'],
                ['لاجیت ماسک',`2 × ${n} × ${n}`,'برای هر پیکسل دو امتیاز در این نمونهٔ آموزشی تولید می‌شود.'],
            ],
        },
        {
            id:'vit', name:'ViT‑B/16',inputs:[['224','ورودی ۲۲۴ × ۲۲۴'],['384','ورودی ۳۸۴ × ۳۸۴ · تنظیم دقیق']],
            source:'https://arxiv.org/abs/2010.11929',sourceLabel:'مقالهٔ ViT و تنظیم دقیق در وضوح بیشتر',
            layers:n=>{
                const patches=(n/16)**2;
                return [
                    ['تصویر RGB',`3 × ${n} × ${n}`,'تصویر سه کانال رنگی دارد.'],
                    ['قطعه‌ها',`${patches} × 768`,'هر قطعه ۱۶×۱۶ و سه کانال دارد. ورودی بزرگ‌تر به قطعه‌های بیشتری تبدیل می‌شود.'],
                    ['بردارها + CLS',`${patches+1} × 768`,'پس از تعبیه، توکن کلاس به دنباله اضافه می‌شود. برای وضوح دیگر، تعبیهٔ مکانی نیاز به سازگاری دارد.'],
                    ['۱۲ بلوک encoder',`${patches+1} × 768`,'در این پیکربندی هر بلوک طول دنباله و عرض بردار را حفظ می‌کند.'],
                    ['بردار CLS','768','سرِ طبقه‌بندی تعداد امتیازها را بر اساس تعداد کلاس‌های مسئله تعیین می‌کند.'],
                ];
            },
        },
    ];

    function atlas(host){
        const overview=U.element(host,'div',null,'vc-layer vc-layer-head');
        for(const label of ['معماری','نوع ورودی','بازنمایی میانی','نوع خروجی']) U.element(overview,'strong',label);
        const over=[
            ['MLP','بردار پیکسل','ویژگیِ متراکم','امتیاز کل تصویر'],
            ['CNN','تصویر','نقشهٔ فضایی','امتیاز کل تصویر'],
            ['U‑Net','تصویر','نقشهٔ کوچک + میان‌بر','امتیاز در هر پیکسل'],
            ['ViT','تصویر','دنبالهٔ قطعه‌ها','امتیاز کل تصویر'],
        ];
        const rows=U.element(host,'div',null,'vc-atlas');
        const controls=U.element(host,'div',null,'nw-controls');
        const result=U.element(host,'div',null,'nw-panel vc-shapes');
        const tabs=U.element(host,'div',null,'vc-actions');
        const detail=U.element(host,'div',null,'vc-outcome');
        detail.setAttribute('aria-live','polite');
        const learnMore=U.element(host,'a');
        let active=0, size=28, step=0;
        function activate(i,direction){
            active=i;
            size=Number(architectures[i].inputs[0][0]);
            step=direction===2?architectures[i].layers(size).length-1:0;
            render();
        }
        over.forEach(([name,...cells],i)=>{
            const row=U.element(rows,'div',null,'vc-layer');
            U.element(row,'strong',name);
            for(const [j,label] of cells.entries()) U.button(row,label,()=>activate(i,j));
        });
        function render(){
            const model=architectures[active], layers=model.layers(size);
            controls.replaceChildren(); tabs.replaceChildren(); result.replaceChildren();
            U.select(controls,'معماری انتخاب‌شده',architectures.map((item,i)=>[String(i),item.name]),String(active),i=>activate(Number(i),0));
            U.select(controls,'ابعاد نمونهٔ ورودی',model.inputs,String(size),n=>{size=Number(n);render();});
            const activeLayer=layers[step];
            for(const [i,[name]] of layers.entries()){
                const b=U.button(tabs,fa(i+1)+' · '+name,()=>{step=i;render();tabs.children[step]?.focus({preventScroll:true});});
                b.setAttribute('aria-pressed',String(i===step));
            }
            U.strip(result,layers.map(([name,shape],i)=>[(i===step?'◀ ':'')+name,shape]));
            detail.replaceChildren(document.createTextNode(activeLayer[0]+' · '));
            const dims=U.element(detail,'bdi',activeLayer[1]);
            dims.dir='ltr';
            detail.append(' · '+activeLayer[2]);
            learnMore.textContent=model.sourceLabel; learnMore.href=model.source;
        }
        render();
        window.VCViewer.attach(host,result,'ابعاد لایه‌های معماری');
    }

    window.VCActivities={activities,atlas};
})();
