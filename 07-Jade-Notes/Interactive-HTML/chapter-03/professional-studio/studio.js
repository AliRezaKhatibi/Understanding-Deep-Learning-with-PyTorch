function hingeWorkbench(host) {
    const pane = panel(host,'واحد ReLU و تابع خطی‌تکه‌ای',
        'هر نقطهٔ شکست را جابه‌جا کنید و تأثیر وزن خروجی را بر شیب ببینید. در نمای تقریب، شکست‌ها با گره‌های درون‌یابی ساخته می‌شوند.');
    const controls = el(pane,'div','pro-controls');
    const editors = el(pane,'div','ch3-unit-inputs');
    const sizes = el(pane,'div','pro-controls');
    const equations = el(pane,'div','pro-equation');
    equations.innerHTML = '<math dir="ltr"><mi>f</mi><mo>(</mo><mi>x</mi><mo>)</mo><mo>=</mo><mi>β</mi><mo>+</mo><mi>m</mi><mi>x</mi><mo>+</mo><mo>∑</mo><msub><mi>a</mi><mi>i</mi></msub><mi>ReLU</mi><mo>(</mo><mi>x</mi><mo>−</mo><msub><mi>t</mi><mi>i</mi></msub><mo>)</mo></math>';
    const summary=el(pane,'div','pro-metrics');
    const graphControls=el(pane,'div','pro-controls');
    const chart=interactivePlot(pane,graphControls,'نمودار ترکیب واحدها');
    let mode='manual', width=4, query=2, beta=1, units;
    const fields=[];
    const defaultUnits=[[1,2],[3,-3],[-2,0],[4,0]];
    select(controls,'حالت استودیو',[['manual','ویرایش واحدها'],['spline','تقریب سینوس با شکست‌های یکنواخت']],v=>{
        mode=v; editors.hidden=mode!=='manual'; sizes.hidden=mode!=='spline'; render();
    });
    select(sizes,'تعداد واحدهای ReLU',[1,2,4,8,16,32].map(n=>[String(n),String(n)]),value=>{
        width=Number(value);render();
    }).value='4';
    sizes.hidden=true;
    slider(controls,'ورودی x',-4,6,.05,2,value=>{query=value;render();}).dir='ltr';
    button(controls,'بازنشانی پارامترها',reset);
    button(controls,'دریافت CSV تابع',()=>{
        const fn=configuration();
        const rows=grid().map(x=>[x,fn.predict(x),mode==='spline'?Math.sin(x):''].join(','));
        save(new Blob([['x,prediction,sine_target',...rows].join('\n')],{type:'text/csv'}),'chapter03-hinges.csv');
    });
    function numberField(parent,label,initial,limitLow,limitHigh,update) {
        const input=el(el(parent,'label','',label),'input');input.type='number';input.step='.1';
        input.min=limitLow;input.max=limitHigh;input.dir='ltr';input.value=initial;
        input.onchange=()=>{
            const value=input.valueAsNumber;
            if(Number.isFinite(value)) update(clamp(value,limitLow,limitHigh));
            sync();render();
        };
        return input;
    }
    const offset=numberField(el(editors,'div'),'عرض از مبدأ β',1,-10,10,value=>beta=value);
    defaultUnits.forEach(([t,a],i)=>{
        const box=el(editors,'fieldset');
        el(box,'legend','','واحد '+(i+1));
        fields.push([numberField(box,'نقطهٔ شکست t',t,-4,6,v=>units[i][0]=v),
                     numberField(box,'وزن خروجی a',a,-10,10,v=>units[i][1]=v)]);
    });
    function sync() {
        offset.value=beta;
        fields.forEach((field,i)=>field.forEach((input,j)=>{input.value=units[i][j];}));
    }
    function reset() {
        beta=1;units=defaultUnits.map(pair=>[...pair]);sync();render();
    }
    function grid(){return Array.from({length:401},(_,i)=>-4+i/40);}
    function configuration() {
        let hinge=units, bias=beta, base=0;
        if(mode==='spline'){
            const knots=Array.from({length:width+2},(_,i)=>-4+10*i/(width+1));
            const slopes=knots.slice(1).map((x,i)=>(Math.sin(x)-Math.sin(knots[i]))/(x-knots[i]));
            base=slopes[0];bias=Math.sin(-4)+4*base;
            hinge=knots.slice(1,-1).map((t,i)=>[t,slopes[i+1]-slopes[i]]);
        }
        const grouped=new Map();
        for(const [t,a] of hinge) grouped.set(t,(grouped.get(t)||0)+a);
        const active=[...grouped.entries()].filter(([t,a])=>t>-4&&t<6&&Math.abs(a)>1e-10);
        const predict=x=>bias+base*x+sum(hinge.map(([t,a])=>a*Math.max(0,x-t)));
        const slope=x=>base+sum(hinge.filter(([t])=>x>t).map(([,a])=>a));
        const atKnot=active.some(([t])=>Math.abs(query-t)<1e-8);
        return {active,predict,slope,atKnot};
    }
    function render(){
        const fn=configuration();
        const xs=[...new Set([...grid(),...fn.active.map(([t])=>t),query])].sort((a,b)=>a-b);
        const series=[{label:'خروجی شبکه',color:'#67dab3',points:xs.map(x=>[x,fn.predict(x)])}];
        const values=[['خروجی شبکه در x',fn.predict(query)],['شکست‌های مؤثر',fn.active.length],
          ['بازه‌های خطی داخل نمودار',fn.active.length+1],['شیب در x',fn.atKnot?'مشتق ندارد':fn.slope(query)]];
        if(mode==='spline'){
            series.push({label:'سینوس',color:'#e3bf68',points:xs.map(x=>[x,Math.sin(x)])});
            values.push(['بیشینهٔ خطا روی نقاط نمودار', Math.max(...xs.map(x=>Math.abs(fn.predict(x)-Math.sin(x))))]);
        }
        metrics(summary,values);
        chart.update({domain:[-4,6],xLabel:'x',yLabel:'f(x)',series,current:[query,fn.predict(query)]});
    }
    reset();
}

function regionWorkbench(host){
    const pane=panel(host,'دادهٔ Iris · مرز تصمیم و خط فعال‌شدن واحدها',
        'دو ویژگی گلبرگ فقط با آمار آموزش استاندارد شده‌اند. خط‌های روشن مرز فعال‌شدن واحدهای پنهان و رنگ پس‌زمینه کلاس پیش‌بینی‌شده است.');
    const data=CHAPTER02_DATA.iris;
    const controls=el(pane,'div','pro-controls');
    const summary=el(pane,'div','pro-metrics');
    const chart=can(pane,600,448,'نقشهٔ ناحیه‌های فعال‌سازی و مرز تصمیم');
    chart.classList.add('ch3-map');chart.dir='ltr';chart.tabIndex=0;
    const status=el(pane,'output','pro-status');
    const color=['#6ad6ac','#e9c678','#8eaff4'];
    const outputColors=['rgba(43,114,88,.7)','rgba(145,107,42,.7)','rgba(61,94,153,.7)'];
    const names=['Setosa','Versicolor','Virginica'], parts=['آموزش','اعتبارسنجی','آزمون'];
    let chosen='shallow', drawLines=true, part='all', cursor=[0,0], view='classes';
    select(controls,'مدل مرز تصمیم',[['shallow','شبکهٔ یک‌لایه · ۶ واحد'],['linear','مدل خطی']],v=>{chosen=v;render();});
    select(controls,'رنگ پس‌زمینه',[['classes','کلاس تصمیم'],['activation','الگوی واحدهای فعال']],v=>{view=v;render();});
    select(controls,'خطوط واحدهای پنهان',[['on','نمایش'],['off','مخفی']],v=>{drawLines=v==='on';render();});
    select(controls,'نقاط داده',[['all','همهٔ بخش‌ها'],['0','آموزش'],['1','اعتبارسنجی'],['2','آزمون']],v=>{part=v;render();});
    const mapX=x=>42+(x+3)*515/6, mapY=y=>400-(y+3)*372/6;
    const unX=x=>(x-42)*6/515-3, unY=y=>(400-y)*6/372-3;
    function forward(x,y){
        let a=[x,y];
        for(let layer=0;layer<data[chosen].length;layer++){
            const {w,b}=data[chosen][layer], prev=a;
            a=w.map((row,i)=>{
                const n=b[i]+sum(row.map((value,j)=>value*prev[j]));
                return layer+1===data[chosen].length?n:Math.max(0,n);
            });
        }
        return a.indexOf(Math.max(...a));
    }
    function pattern(x,y){
        const {w,b}=data.shallow[0];
        return w.map(([w0,w1],i)=>Number(w0*x+w1*y+b[i]>0));
    }
    function updateInfo(){
        const [x,y]=cursor;
        status.textContent='طول استاندارد '+fmt(x)+' · عرض استاندارد '+fmt(y)+' · کلاس '+names[forward(x,y)]+
            (chosen==='shallow'?' · الگوی فعال‌سازی '+pattern(x,y).join(''):'');
    }
    function render(){
        const ctx=chart.getContext('2d');
        ctx.fillStyle='#112923';ctx.fillRect(0,0,600,448);
        for(let py=28;py<400;py+=5)for(let px=42;px<557;px+=5){
            const x=unX(px+2),y=unY(py+2);
            if(view==='activation'&&chosen==='shallow'){
                const key=parseInt(pattern(x,y).join(''),2);
                ctx.fillStyle='hsl('+((key*137)%360)+' 38% '+(25+key%12)+'%)';
            }else ctx.fillStyle=outputColors[forward(x,y)];
            ctx.fillRect(px,py,5,5);
        }
        ctx.save();ctx.beginPath();ctx.rect(42,28,515,372);ctx.clip();
        if(drawLines&&chosen==='shallow'){
            const {w,b}=data.shallow[0];
            for(let i=0;i<w.length;i++){
                const [w0,w1]=w[i];
                if(Math.abs(w0)+Math.abs(w1)<1e-10)continue;
                ctx.strokeStyle='#ffffffb0';ctx.lineWidth=1.3;ctx.beginPath();
                if(Math.abs(w1)<1e-10){
                    const x=mapX(-b[i]/w0);ctx.moveTo(x,28);ctx.lineTo(x,400);
                }else{
                    ctx.moveTo(mapX(-3),mapY((-b[i]+3*w0)/w1));ctx.lineTo(mapX(3),mapY((-b[i]-3*w0)/w1));
                }
                ctx.stroke();
            }
        }
        data.coordinates.forEach(([x,y],i)=>{
            if(part!=='all'&&Number(part)!==data.flags[i])return;
            ctx.fillStyle=color[data.labels[i]];ctx.strokeStyle='#132820';ctx.lineWidth=1.2;
            ctx.beginPath();ctx.arc(mapX(x),mapY(y),data.flags[i]===2?4.9:3.6,0,Math.PI*2);ctx.fill();ctx.stroke();
        });
        ctx.restore();
        ctx.fillStyle='#edf3ef';ctx.font='13px system-ui';ctx.textAlign='center';ctx.direction='ltr';
        for(const tick of [-3,-2,-1,0,1,2,3]){
            ctx.fillText(tick,mapX(tick),418);ctx.fillText(tick,25,mapY(tick)+4);
        }
        ctx.fillText('Petal length (standardized)',300,439);ctx.textAlign='left';
        ctx.fillText('Petal width (standardized)',42,20);
        metrics(summary,data.scores[chosen].map((value,i)=>[parts[i],fmt(100*value)+'٪']));
        updateInfo();
    }
    chart.addEventListener('pointermove',event=>{
        const box=chart.getBoundingClientRect();
        cursor=[clamp(unX((event.clientX-box.left)*600/box.width),-3,3),
            clamp(unY((event.clientY-box.top)*448/box.height),-3,3)];
        updateInfo();
    });
    chart.addEventListener('keydown',event=>{
        const action={ArrowLeft:[-.1,0],ArrowRight:[.1,0],ArrowUp:[0,.1],ArrowDown:[0,-.1]}[event.key];
        if(!action)return;
        event.preventDefault();cursor=cursor.map((n,i)=>clamp(n+action[i],-3,3));updateInfo();
    });
    const refs=el(pane,'p','pro-source','سبز: Setosa · طلایی: Versicolor · آبی: Virginica · نقطهٔ بزرگ‌تر: آزمون · ');
    el(refs,'a','','منبع Iris · UCI').href='https://doi.org/10.24432/C56C76';
    render();
}

function setupChapter03(){
    hingeWorkbench(document.getElementById('ch3-hinges'));
    regionWorkbench(document.getElementById('ch3-regions'));
    const host=document.getElementById('ch3-benchmark');
    const cap=CHAPTER02_DATA.capacity;
    const note=panel(host,'مقایسهٔ ظرفیت روی Fashion-MNIST',
        'هر دو شبکه فقط یک لایهٔ پنهان دارند. عرض و دوره بر اساس اعتبارسنجی انتخاب شدند. مدل منتخب: '+cap.width+' واحد، دورهٔ '+cap.epoch+'.');
    tableOf(el(note,'div','ch2-scroll'),['عرض لایهٔ پنهان','پارامترها','دورهٔ منتخب','صحت اعتبارسنجی'],
        cap.validation.map(row=>[row.width,row.parameters,row.epoch,fmt(100*row.accuracy)+'٪']));
    benchmarkStudio(host);
    digitStudio(document.getElementById('ch3-digits'));
    imageStudio(document.getElementById('ch3-pixels'),'pixel');
    imageStudio(document.getElementById('ch3-mask'),'mask');
    for(const btn of document.querySelectorAll('[data-ch3-video]')){
        btn.addEventListener('click',()=>{
            const blob=new Blob([from64(document.getElementById(btn.dataset.ch3Video).textContent.trim())],{type:'video/webm'});
            const video=el(btn.parentElement,'video');video.controls=true;video.src=URL.createObjectURL(blob);
            window.addEventListener('pagehide',()=>URL.revokeObjectURL(video.src),{once:true});
            btn.remove();video.play().catch(()=>{});
        },{once:true});
    }
}
window.addEventListener('DOMContentLoaded',setupChapter03);
