(() => {
    'use strict';
    const U=window.NWUI, M=window.NWMath, {colors}=U, {fa}=window.VCViewer;
    const point=(x,y,color=colors[2])=>({x,y,color});
    const curve=(name,data,color=colors[0])=>({name,data,color});
    const fixed=[60,70,80];

    const controls=[
        ['آستانهٔ گرم',24,36,1,30],
        ['دما (سلسیوس)',-40,45,1,20],
        ['ردیف خانه',1,3,1,1],
        ['ساعت مطالعه',0,5,.25,2.5],
        ['پیش‌بینی دوم',60,80,1,73],
        ['شیوهٔ استفاده از داده',1,3,1,1],
        ['مسافت (km)',0,14,.5,8],
        ['تعداد مهرهٔ طلایی',0,8,1,5],
        ['پاسخ‌های درست از پنج',0,5,1,4],
        null,
        ['نوع خروجی',1,3,1,1],
        ['تعداد انتخاب',1,100,1,40],
        ['دمای نمونه‌گیری',.25,2.5,.05,1],
        ['شدت نهفته z',0,5,.25,2],
        ['نسبت حرکت t',0,1,.05,.5],
        ['ضریب تنزیل γ',0,1,.05,1],
        ['تعداد گام‌های مقایسه',1,3,1,3],
        ['تعداد عکس آموزش',4,16,1,12],
        ['دفعات مراجعه به آزمون در زمان توسعه',0,5,1,0],
    ];
    const guides=[
        'نشان طلایی دمای تازه است. جای آستانه را حرکت دهید و ببینید آیا یک مرزِ سازگار با چهار نمونه به‌دست می‌آید.',
        'نقطهٔ طلایی تبدیل دقیق دمای انتخابی است. شیب و نقطهٔ شروع خط را در شکل پیدا کنید.',
        'هر ستون یک متغیر و هر ردیف یک نمونه است. انتخاب خانه، همان ورودی و برچسب را برجسته می‌کند.',
        'مدل با هر ساعت مطالعه، ده واحد به پیش‌بینی می‌افزاید. نقطهٔ طلایی پیش‌بینی متن را نشان می‌دهد.',
        'هر میله فاصلهٔ قدر مطلق بین پیش‌بینی و مقدار مشاهده‌شده است. با تغییر پیش‌بینی دوم، MAE را دنبال کنید.',
        'نوع اطلاعات در دسترس را عوض کنید تا هدف سه روش را کنار دادهٔ یکسان مقایسه کنید.',
        'ارتفاع نقطه روی خط، هزینهٔ تخمینی است. بخش ثابت حتی در مسافت صفر باقی می‌ماند.',
        'تعداد کل مهره‌ها هشت است. با تغییر شمار مهرهٔ طلایی، دو سهم روی هم دقیقاً یک می‌مانند.',
        'هر خانه یک نمونه است. از ۵ نمونهٔ آموزشی می‌توان نحوهٔ محاسبه را دید. برآورد عملکرد واقعی دادهٔ بیشتری می‌خواهد.',
        'روی خانه‌های ماسک بزنید. سهم ناحیه و محل خانه‌های منتخب را در مقایسه نگه دارید.',
        'از همان ورودی می‌توان پاسخ بله/خیر، جعبه یا ماسک گرفت. نوع خروجی تعیین می‌کند چه اطلاعاتی باقی می‌ماند.',
        'میله‌ها تعداد مورد انتظار را نشان می‌دهند. در نمونه‌گیری تصادفی تعداد مشاهده‌شده پیرامون این مقدار تغییر می‌کند.',
        'دمای یک همان احتمال‌های مثال را بازسازی می‌کند. دمای کمتر، اختلاف گزینه‌ها را بیشتر می‌کند.',
        'هر سه پاسخ از یک مقدار z به‌دست می‌آیند. هر حسگر شیب پاسخ خود را دارد.',
        'با حرکت t از صفر به یک، نقطه از A به B می‌رود. t برابر ۰٫۵ نقطهٔ میانه را نشان می‌دهد.',
        'با γ برابر یک بازده همان مجموع مثال است. کم‌کردن γ وزن پاداشِ دیرتر را پایین می‌آورد.',
        'نقطهٔ هر گام مجموع پاداش‌های دریافت‌شده تا همان گام است. برندهٔ قدم اول می‌تواند در پایان تغییر کند.',
        'اندازهٔ آموزش را تغییر دهید. چهار نمونه در اعتبارسنجی می‌مانند و بقیه برای آزمون کنار گذاشته می‌شوند.',
        'آزمون تازه در پایان باز می‌شود. هر بار که نتیجه‌اش در انتخاب مدل اثر بگذارد، برآورد مستقل تضعیف می‌شود.',
    ];
    const related=['lab-rule','lab-rule','lab-reg','lab-reg','lab-reg','lab-cluster','lab-reg','lab-cls','real-digits','lab-mask','real-coins','lab-gen','lab-token','lab-latent','lab-latent','lab-rl','lab-rl','lab-split','lab-split'];
    const names=[
        'مرز دما','رابطهٔ سلسیوس و فارنهایت','ردیف داده و هدف','پیش‌بینی نمره','خطاهای قدر مطلق',
        'سه شیوهٔ استفاده از داده','خط هزینهٔ سفر','سهم مهره‌ها','محاسبهٔ صحت','شبکهٔ ماسک',
        'یک تصویر، سه نوع خروجی','فراوانی مورد انتظار','توزیع توکن بعد','پاسخ سه حسگر','درون‌یابی در صفحه',
        'بازده دو مسیر','مسیرهای پاداش','تقسیم ۲۰ نمونه','استقلال آزمون',
    ];

    function meter(parent,segments) {
        const bar=U.element(parent,'div',null,'vc-meter');
        bar.setAttribute('role','img');
        bar.setAttribute('aria-label',segments.map(([label,count])=>label+': '+count).join('، '));
        for(const [label,count,color] of segments) {
            const chunk=U.element(bar,'span');
            chunk.title=label+' · '+count;
            chunk.style.flexGrow=count;
            chunk.style.background=color;
        }
        U.strip(parent,segments.map(([label,count])=>[label,String(count)]));
    }

    function outputSketch(parent,value) {
        const chart=U.svg(parent,380,170,'نمای سادهٔ خروجی روی صحنهٔ فرضی');
        U.shape(chart,'rect',{x:40,y:18,width:300,height:135,rx:10,fill:'var(--soft)',stroke:'var(--line)'});
        U.shape(chart,'path',{d:'M50 135 H328 M294 37 V135',stroke:'var(--line)',fill:'none'});
        U.shape(chart,'circle',{cx:182,cy:54,r:14,fill:value===3?'var(--jade)':'var(--muted)'});
        U.shape(chart,'path',{d:'M182 70 V112 M159 86 L182 77 L205 86 M182 110 L169 135 M182 110 L195 135',
            stroke:value===3?'var(--jade)':'var(--muted)','stroke-width':9,'stroke-linecap':'round',fill:'none'});
        if(value===2) U.shape(chart,'rect',{x:152,y:33,width:60,height:108,fill:'none',stroke:'var(--accent)','stroke-width':3});
        U.strip(parent,[[['برچسب','جعبه','ماسک ساده‌شده'][value-1],['شخص در عکس هست','تقریب محل با مختصات','پوشش ناحیهٔ شخص'][value-1]]]);
    }

    function response(number,parent,value,mask,redraw,axisMode) {
        const format=M.format;
        const line=(panel,domain,xLabel,yLabel,curves,marker,points=[],guides=[])=>{
            const transform=y=>Math.sign(y)*Math.log10(1+Math.abs(y));
            const pointY=([x,y])=>[x,transform(y)];
            const series=list=>list.map(item=>({...item,data:item.data.map(pointY)}));
            const log=axisMode==='symlog';
            U.line(panel,log?{
                domain:[domain[0],domain[1].map(transform)],xLabel,yLabel:'مقیاس لگاریتمی متقارن',
                curves:series(curves),marker:marker&&pointY(marker),
                points:points.map(p=>({...p,y:transform(p.y)})),guides:series(guides),
            }:{domain,xLabel,yLabel,curves,marker,points,guides});
            if(log) U.element(panel,'p','محور دوم مقدار sign(y) × log₁₀(1 + |y|) را نشان می‌دهد. مقدار محاسبه‌شده در کارت پایین در واحد اصلی باقی می‌ماند.','vc-caption');
        };
        switch(number) {
        case 1: {
            const samples=[24,27,33,35].map((x,i)=>point(x,i<2?.25:.75,colors[i<2?1:0]));
            line(parent,[[23,37],[0,1]],'دما °C','جایگاه آموزشی',[],[34,.55],samples,
                [{name:'آستانه',data:[[value,0],[value,1]],color:colors[3],dash:'4 3'}]);
            U.strip(parent,[['دمای آزمون',34],['تصمیم',34>value?'گرم':'معتدل']]);
            break;
        }
        case 2:
            line(parent,[[-40,45],[-42,116]],'°C','°F',[curve('تبدیل دما',[[-40,-40],[45,113]])],[value,value*1.8+32]);
            U.strip(parent,[['تبدیل دقیق',format(value*1.8+32)+' °F']]); break;
        case 3: {
            const a=[60,80,100][value-1];
            U.strip(parent,[['شمارهٔ نمونه',value],['ورودی · متراژ',a+' m²'],['هدف · قیمت',a*2]]);
            U.bars(parent,[[60,120],[80,160],[100,200]].map(([x,y])=>[String(x)+' m²',y,x===a?colors[2]:colors[0]]),0,220,'هدف فرضی هر خانه'); break;
        }
        case 4:
            line(parent,[[0,5],[40,100]],'ساعت','نمره',[curve('مدل',[ [0,45],[5,95] ])],[value,45+10*value]);
            U.strip(parent,[['پیش‌بینی',format(45+10*value)] ]);
            break;
        case 5: {
            const errors=[58,value,79].map((v,i)=>Math.abs(v-fixed[i]));
            U.bars(parent,errors.map((e,i)=>['نمونه '+(i+1),e]),0,12,'قدر مطلق خطاها');
            U.strip(parent,[['MAE',format(M.sum(errors)/3)]]); break;
        }
        case 6:
            U.strip(parent,[
                ['دادهٔ ورودی','چهار تصویر میوه'],
                [['نظارت‌شده','بدون نظارت','خودنظارتی'][value-1],
                 ['تصویر + نام میوه','تصویرهای بدون نام','تصویر با بخشی که پوشانده شده'][value-1]],
                ['هدف',['تشخیص نام','پیداکردن گروه‌های مشابه','پیش‌بینی بخش پوشانده‌شده'][value-1]],
            ]); break;
        case 7:
            line(parent,[[0,14],[0,100]],'مسافت km','واحد هزینه',[curve('هزینهٔ فرضی',[[0,20],[14,90]])],[value,20+5*value]);
            U.strip(parent,[['هزینه',format(20+5*value)]]); break;
        case 8:
            meter(parent,[['طلایی',value,colors[2]],['یشمی',8-value,colors[0]]]);
            U.strip(parent,[['احتمال طلایی',format(100*value/8)+'%'],['احتمال یشمی',format(100*(8-value)/8)+'%']]); break;
        case 9:
            meter(parent,[['درست',value,colors[0]],['خطا',5-value,colors[3]]]);
            U.strip(parent,[['صحت',value*20+'%']]); break;
        case 10: {
            const grid=U.element(parent,'div',null,'vc-data-grid');
            mask.forEach((v,i)=>{
                const b=U.button(grid,String(v),()=>{mask[i]=1-v;redraw();parent.querySelectorAll('.vc-cell')[i]?.focus({preventScroll:true});});
                b.className='vc-cell';
                b.setAttribute('aria-label','پیکسل ماسک '+(i+1));
                b.setAttribute('aria-pressed',String(Boolean(v)));
            });
            U.strip(parent,[['پیکسل درخت',M.sum(mask)+' / 4'],['سهم',25*M.sum(mask)+'%']]); break;
        }
        case 11: outputSketch(parent,value); break;
        case 12:
            U.bars(parent,[['طلایی',value/2,colors[2]],['یشمی',value/4],['کرمی',value/4,colors[1]]],0,50,'تعداد مورد انتظار');
            U.strip(parent,[['تعداد انتخاب',value]]); break;
        case 13: {
            const p=M.softmax([.5,.3,.2].map(n=>Math.log(n)/value));
            U.bars(parent,['آفتابی','بارانی','ابری'].map((l,i)=>[l,p[i]*100,colors[i]]),0,100,'احتمال درصد'); break;
        }
        case 14: {
            const sensors=[['A',2*value],['B',value+1,colors[1]],['C',3*value,colors[2]]];
            U.bars(parent,sensors,0,15,'پاسخ حسگر');
            U.strip(parent,[['عامل مشترک z',value]]); break;
        }
        case 15:
            line(parent,[[0,5],[0,7]],'x','y',[curve('پاره‌خط A تا B',[[0,2],[4,6]])],[4*value,2+4*value],[point(0,2,colors[1]),point(4,6,colors[0])]);
            U.strip(parent,[['مختصات',`(${format(4*value)}, ${format(2+4*value)})`]]); break;
        case 16:
            U.bars(parent,[['مسیر اول',2+value*3],['مسیر دوم',4,colors[1]]],0,6,'بازده'); break;
        case 17: {
            const a=[[0,0],[1,4],[2,1],[3,1]],b=[[0,0],[1,1],[2,3],[3,5]];
            line(parent,[[0,3],[0,5]],'گام','مجموع پاداش',[curve('A',a.slice(0,value+1)),curve('B',b.slice(0,value+1),colors[1])],[value,b[value][1]]);
            break;
        }
        case 18:
            meter(parent,[['آموزش',value,colors[0]],['اعتبارسنجی',4,colors[2]],['آزمون',16-value,colors[1]]]); break;
        case 19:
            meter(parent,[['آموزش',7,colors[0]],['آزمون',3,colors[1]]]);
            U.strip(parent,[['مراجعه هنگام توسعه',value],['وضعیت آزمون',value===0?'تازه':'استقلال تضعیف شده']]); break;
        }
    }

    function mount() {
        for(const fig of document.querySelectorAll('.vc-example')) {
            const number=Number(fig.dataset.example),spec=controls[number-1],mask=[1,0,1,1];
            const title=fig.querySelector('h4');
            title.textContent='شکل نمونهٔ '+fa(number)+' · '+names[number-1];
            const toolbar=U.element(fig,'div',null,'nw-controls'), panel=U.element(fig,'div',null,'nw-panel');
            let value=spec?.[4],axisMode='linear';
            function draw(){
                panel.replaceChildren();
                response(number,panel,value,mask,draw,axisMode);
            }
            if(spec) U.slider(toolbar,...spec,v=>{value=v;draw();});
            if([2,4,7,17].includes(number)) U.select(toolbar,'مقیاس محور عمودی',
                [['linear','خطی در واحد اصلی'],['symlog','لگاریتمی متقارن']],axisMode,v=>{axisMode=v;draw();});
            const cap=U.element(fig,'figcaption',guides[number-1]+' ');
            const link=U.element(cap,'a','آزمایشگاه مرتبط');
            link.href='#'+related[number-1];
            window.VCViewer.attach(fig,panel,title.textContent);
            draw();
            U.responsive(panel,draw);
        }
    }

    window.VCExamples={mount};
})();
