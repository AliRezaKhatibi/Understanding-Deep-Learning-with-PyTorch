(() => {
    'use strict';
    const M=window.NWMath, U=window.NWUI, {sequence,format,clamp,sum,activations}=M;
    const {colors}=U;
    const chartCurve=(name,color,low,high,fn) => ({name,color,data:sequence(81,i=>{
        const x=M.lerp(low,high,i/80);
        return [x,fn(x)];
    })});
    const activationOptions=[['step','پلهٔ پرسپترون'],['linear','خطی'],['relu','ReLU'],['sigmoid','Sigmoid'],['tanh','Tanh']];
    const programs = () => Object.fromEntries(window.NW_DATA.notebook.cells.filter(c=>c.cell_type==='code')
        .map(cell=>[cell.metadata.lab,cell.source.join('')]));

    function make(parent, id, title, caption) {
        const lab = U.panel(parent,title,caption);
        lab.article.id='nw-'+id;
        lab.article.dataset.experiment=id;
        const script = programs()[id];
        lab.code=U.pythonTools(lab.article,id,script);
        lab.setCode=args => {
            const prefix=Object.entries(args).map(([key,value])=>key+' = '+JSON.stringify(value)).join('\n');
            const rest=script.split('# ---\n')[1] || script;
            lab.code(prefix+'\n# ---\n'+rest);
        };
        return lab;
    }

    function neuron(parent) {
        const lab=make(parent,'neuron','درون یک نورون','وزن تعیین می‌کند هر ورودی چه سهمی دارد. بایاس به جمع اضافه می‌شود و تابع فعال‌سازی روی حاصل اعمال می‌شود.');
        let x1=.8,x2=-.3,w1=1.5,w2=.7,b=.2,act='relu',zoom=1;
        const params=[['ورودی x₁',x1,x=>x1=x],['ورودی x₂',x2,x=>x2=x],['وزن w₁',w1,x=>w1=x],
            ['وزن w₂',w2,x=>w2=x],['بایاس',b,x=>b=x]];
        for (const [label,start,set] of params) U.slider(lab.controls,label,-2,2,.1,start,x=>{set(x);draw();});
        U.select(lab.controls,'فعال‌سازی',activationOptions,act,x=>{act=x;draw();});
        U.select(lab.controls,'بزرگ‌نمایی منحنی',[['1','نمای عادی'],['2','۲ برابر'],['4','۴ برابر']],'1',x=>{zoom=Number(x);draw();});
        function draw() {
            const f=activations[act], z=x1*w1+x2*w2+b, a=f(z);
            U.metrics(lab.metrics,[['سهم x₁',x1*w1],['سهم x₂',x2*w2],['پیش‌فعال‌سازی z',z],['خروجی',a]]);
            lab.stage.replaceChildren();
            const r=5/zoom,xlo=z-r,xhi=z+r;
            const curve=chartCurve('',colors[0],xlo,xhi,f);
            const ys=curve.data.map(p=>p[1]), lo=Math.min(0,...ys),hi=Math.max(1,...ys);
            U.line(lab.stage,{domain:[[xlo,xhi],[lo,hi]],xLabel:'z',yLabel:'f(z)',curves:[curve],marker:[z,a]});
            U.bars(lab.stage,[['w₁x₁',x1*w1],['w₂x₂',x2*w2],['b',b]],-4,4,'سهم‌های علامت‌دار در جمع نورون');
            lab.setCode({x1,x2,w1,w2,b,act});
        }
        draw();
        U.responsive(lab.stage,draw);
    }

    function decisionLine(w1,w2,b) {
        const sides=[-1.6,1.6], candidates=[];
        if(w2!==0) for(const x of sides) candidates.push([x,(-b-w1*x)/w2]);
        if(w1!==0) for(const y of sides) candidates.push([(-b-w2*y)/w1,y]);
        return candidates.filter(([x,y])=>Math.abs(x)<=1.60001 && Math.abs(y)<=1.60001).slice(0,2);
    }

    function boundary(parent) {
        const lab=make(parent,'boundary','پرسپترون و مرز تصمیم','هر رنگ یک تصمیم است. مرز نقاطی را نشان می‌دهد که جمع وزن‌دارشان صفر می‌شود. هیچ آموزش خودکاری در این آزمایش انجام نمی‌شود.');
        const samples=[[-1,-1,0],[-1,1,0],[1,-1,1],[1,1,1],[.5,.7,1],[-.5,-.7,0]];
        let w1=1,w2=.35,b=0;
        U.slider(lab.controls,'وزن افقی',-2,2,.05,w1,v=>{w1=v;draw();});
        U.slider(lab.controls,'وزن عمودی',-2,2,.05,w2,v=>{w2=v;draw();});
        U.slider(lab.controls,'بایاس مرز',-2,2,.05,b,v=>{b=v;draw();});
        function draw() {
            const predict=(x,y)=>Number(w1*x+w2*y+b>=0);
            const count=samples.filter(([x,y,t])=>predict(x,y)===t).length;
            U.metrics(lab.metrics,[['پاسخ درست',count+' از '+samples.length],
                ['وضعیت مرز',w1===0&&w2===0?'خروجی ثابت':(decisionLine(w1,w2,b).length===2?'خط در قاب':'مرز خارج از قاب')]]);
            lab.stage.replaceChildren();
            U.line(lab.stage,{domain:[[-1.6,1.6],[-1.6,1.6]],xLabel:'x₁',yLabel:'x₂',field:predict,curves:[],
                guides:[{name:'مرز z=0',data:decisionLine(w1,w2,b),color:colors[2],dash:'5 4'}],
                points:samples.map(([x,y,t])=>({x,y,color:colors[t===1?0:1]}))});
            U.legend(lab.stage,[{name:'هدف ۱',color:colors[0]},{name:'هدف ۰',color:colors[1]}]);
            lab.setCode({w1,w2,b,samples});
        }
        draw();
        U.responsive(lab.stage,draw);
    }

    function xorLab(parent) {
        const lab=make(parent,'xor','مسئلهٔ XOR و نقش لایهٔ پنهان','XOR زمانی ۱ است که دقیقاً یکی از دو ورودی ۱ باشد. شبکهٔ دوم دو واحد ReLU دارد و وزن‌های آن برای همین مثال به‌صورت تحلیلی تنظیم شده‌اند.');
        let kind='hidden',gain=2;
        U.select(lab.controls,'مدل XOR',[['linear','یک پرسپترون · قاعده OR'],['hidden','دو واحد ReLU']],kind,v=>{kind=v;draw();});
        U.slider(lab.controls,'وزن مسیر دوم ReLU',0,3,.1,gain,v=>{gain=v;draw();});
        function draw() {
            const pred=(x,y)=>kind==='linear'?Number(x+y>=.5):Number(Math.max(0,x+y)-gain*Math.max(0,x+y-1)>=.5);
            const results=M.xorPoints.map(([x,y,t])=>[x,y,t,pred(x,y)]);
            U.metrics(lab.metrics,[['تطابق با XOR',results.filter(p=>p[2]===p[3]).length+' / 4'],['معیار تصمیم','امتیاز ≥ 0.5']]);
            lab.stage.replaceChildren();
            U.line(lab.stage,{xLabel:'x₁',yLabel:'x₂',domain:[[-.2,1.2],[-.2,1.2]],field:pred,curves:[],
                points:results.map(([x,y,t])=>({x,y,color:colors[t?0:1]}))});
            U.strip(lab.stage,results.map(([x,y,t,p])=>[`(${x}, ${y})`,'هدف '+t+' · تصمیم '+p]));
            lab.setCode({kind,gain});
        }
        draw();
        U.responsive(lab.stage,draw);
    }

    function architecture(parent) {
        const lab=make(parent,'architecture','طراحی شبکه و اندازهٔ لایه‌ها','ابعاد لایه‌ها را تغییر دهید. نمودار برای هر لایه حداکثر شش واحد نمایشی رسم می‌کند. تعداد واقعی واحدها و پارامترها در زیر آن ثبت شده است.');
        let input=4, hidden=6, depth=2, output=2;
        const settings=[['ابعاد ورودی',input,12,v=>input=v],['عرض لایه',hidden,32,v=>hidden=v],
            ['لایهٔ پنهان',depth,6,v=>depth=v],['ابعاد خروجی',output,10,v=>output=v]];
        for(const [label,start,max,set] of settings) U.slider(lab.controls,label,1,max,1,start,v=>{set(v);draw();});
        function draw() {
            const sizes=[input,...Array(depth).fill(hidden),output], counts=M.parameterCounts(sizes);
            const weights=sum(counts.map(x=>x[0])),biases=sum(counts.map(x=>x[1]));
            U.metrics(lab.metrics,[['وزن‌ها',weights],['بایاس‌ها',biases],['کل پارامترهای قابل‌آموزش',weights+biases]]);
            lab.stage.replaceChildren();
            const width=clamp(Math.floor(lab.stage.clientWidth-18)||450,215,560);
            const root=U.svg(lab.stage,width,176,'شماتیک شبکه با '+sizes.join('، ')+' واحد در لایه‌ها');
            const positions=sizes.map((n,i)=>sequence(Math.min(n,6),j=>[
                20+i*(width-40)/(sizes.length-1),27+(j+.5)*112/Math.min(n,6)]));
            for(let i=1;i<positions.length;i++) for(const [x1,y1] of positions[i-1]) for(const [x2,y2] of positions[i]) {
                U.shape(root,'line',{x1,y1,x2,y2,stroke:'var(--nw-b)','stroke-opacity':.26});
            }
            positions.forEach((column,i)=>{
                const color=colors[i===0?1:i===positions.length-1?2:0];
                for(const [cx,cy] of column) U.shape(root,'circle',{cx,cy,r:5,fill:color});
                U.shape(root,'text',{x:column[0][0],y:160,'text-anchor':'middle'},String(sizes[i]));
            });
            U.strip(lab.stage,counts.map(([weights,bias],i)=>['لایهٔ '+(i+1),weights+' وزن + '+bias+' بایاس']));
            lab.setCode({sizes});
        }
        draw();
        U.responsive(lab.stage,draw);
    }

    function sampleGrids() {
        return window.NW_DATA.patches.map(({name,side,pixels})=>[name,M.matrix(side,side,(y,x)=>pixels[y*side+x]/255)]);
    }

    function convolution(parent) {
        const lab=make(parent,'convolution','کانولوشن روی نمونهٔ واقعی','کرنل، گام و حاشیه‌گذاری را تغییر دهید. عملیات رایج در کتابخانه‌های یادگیری عمیق، همبستگی متقابل است و کرنل در اینجا وارونه نمی‌شود.');
        const grids=sampleGrids();
        let image=0,stride=1,pad=1,kernel=M.kernels.sobelX.map(row=>row.slice());
        U.select(lab.controls,'نمونهٔ ورودی',grids.map(([name],i)=>[String(i),name]),'0',v=>{image=Number(v);draw();});
        const presets=[['sobelX','لبهٔ عمودی'],['sobelY','لبهٔ افقی'],['laplace','لاپلاس'],['blur','هموارساز'],['sharpen','تیزکننده'],['identity','همانی'],['custom','دلخواه']];
        const preset = U.select(lab.controls,'نوع کرنل',presets,'sobelX',v=>{
            if(v==='custom') return;
            kernel=M.kernels[v].map(row=>row.slice());
            fields.forEach((f,i)=>f.value=format(kernel[Math.floor(i/3)][i%3],6));
            draw();
        });
        U.select(lab.controls,'گام کرنل',[['1','۱'],['2','۲'],['3','۳']],'1',v=>{stride=Number(v);draw();});
        U.select(lab.controls,'حاشیهٔ صفر',[['0','بدون حاشیه'],['1','یک پیکسل']],'1',v=>{pad=Number(v);draw();});
        const fields=[], editor=U.element(lab.article,'div',null,'nw-kernel');
        lab.article.insertBefore(editor,lab.stage);
        for(let i=0;i<9;i++){
            const field=U.element(editor,'input');
            Object.assign(field,{type:'number',step:'0.1',min:-8,max:8,value:kernel[Math.floor(i/3)][i%3]});
            field.setAttribute('aria-label','درایهٔ کرنل '+(i+1));
            field.addEventListener('change',()=>{
                const y=Math.floor(i/3),x=i%3,value=field.valueAsNumber;
                if(Number.isFinite(value)) kernel[y][x]=clamp(value,-8,8);
                field.value=kernel[y][x];
                preset.value='custom';
                draw();
            });
            fields.push(field);
        }
        function draw(){
            const input=grids[image][1], output=M.correlate(input,kernel,stride,pad);
            const quantized=input.map(row=>row.map(x=>Math.round(x*255)));
            lab.stage.replaceChildren();
            const group=U.element(lab.stage,'div',null,'nw-figures');
            U.heat(group,input,'ورودی خاکستری');
            U.heat(group,output,'خروجی علامت‌دار',{signed:true});
            const peak=Math.max(...output.map(row=>Math.max(...row.map(Math.abs))));
            U.metrics(lab.metrics,[['ابعاد خروجی',output.length+' × '+output[0].length],['بزرگ‌ترین دامنهٔ پاسخ',peak],['پاسخ بالا-چپ',output[0][0]]]);
            lab.setCode({pixels:quantized,kernel,stride,pad});
        }
        draw();
    }

    function pooling(parent) {
        const lab=make(parent,'pooling','تجمیع، گام و از دست رفتن جزئیات','بیشینه‌گیری به پاسخ محلی قوی حساس است. میانگین‌گیری کل پنجره را خلاصه می‌کند. پنجره‌هایی که کامل داخل تصویر جا نمی‌شوند کنار گذاشته می‌شوند.');
        const grids=sampleGrids();
        grids.push(['شطرنجی مصنوعی',M.matrix(28,28,(y,x)=>(x+y)%2)]);
        let image=grids.length-1,size=2,stride=2,shift=0;
        U.select(lab.controls,'ورودی تجمیع',grids.map(([name],i)=>[String(i),name]),String(image),v=>{image=Number(v);draw();});
        U.slider(lab.controls,'اندازهٔ پنجره',2,5,1,size,v=>{size=v;draw();});
        U.slider(lab.controls,'گام تجمیع',1,5,1,stride,v=>{stride=v;draw();});
        U.slider(lab.controls,'جابجایی افقی چرخشی',0,5,1,shift,v=>{shift=v;draw();});
        function draw() {
            const base=grids[image][1], input=base.map(row=>row.map((_,x)=>row[(x+shift)%row.length]));
            const max=M.pool(input,size,stride,'max'),mean=M.pool(input,size,stride,'mean');
            lab.stage.replaceChildren();
            const group=U.element(lab.stage,'div',null,'nw-figures');
            U.heat(group,input,'ورودی');
            U.heat(group,max,'بیشینه‌گیری');
            U.heat(group,mean,'میانگین‌گیری');
            U.metrics(lab.metrics,[['ابعاد خروجی',max.length+' × '+max[0].length],['اولین خانه، بیشینه',max[0][0]],['اولین خانه، میانگین',mean[0][0]]]);
            lab.setCode({pixels:input.map(row=>row.map(x=>Math.round(x*255))),size,stride});
        }
        draw();
    }

    function gradients(parent) {
        const lab=make(parent,'gradients','پس‌انتشار روی یک زنجیرهٔ کوچک','مدل ابتدا tanh(w×x) و سپس خروجی v×a را می‌سازد. برای یک نمونه، گرادیان دستی را با تقریب تفاضل مرکزی بسنجید و چند گام آموزش را اجرا کنید.');
        let w=.3,v=.8,x=1,target=.6,rate=.2,steps=10;
        const parameters=[['وزن اول',-2,2,.05,w,t=>w=t],['وزن دوم',-2,2,.05,v,t=>v=t],['ورودی',-2,2,.1,x,t=>x=t],
            ['پاسخ مرجع',-2,2,.1,target,t=>target=t],['نرخ یادگیری',0,2,.05,rate,t=>rate=t],['تعداد گام',0,40,1,steps,t=>steps=t]];
        for(const [label,min,max,step,start,set] of parameters) U.slider(lab.controls,label,min,max,step,start,t=>{set(t);draw();});
        function draw(){
            const trace=M.train(w,v,x,target,rate,steps), first=trace[0],last=trace.at(-1), eps=1e-4;
            const numeric=(M.chain(w+eps,v,x,target).loss-M.chain(w-eps,v,x,target).loss)/(2*eps);
            U.metrics(lab.metrics,[['گرادیان تحلیلی w',first.dw],['گرادیان عددی w',numeric],['زیان آغاز',first.loss],['زیان پایان',last.loss]]);
            lab.stage.replaceChildren();
            const cap=Math.max(...trace.map(t=>t.loss));
            const log=cap>50;
            const values=trace.map(t=>[t.step,log?Math.log10(1+t.loss):t.loss]);
            U.line(lab.stage,{domain:[[0,Math.max(1,steps)],[0,Math.max(.001,...values.map(t=>t[1]))*1.04]],xLabel:'گام',
                yLabel:log?'log₁₀(1 + L)':'زیان L',curves:[{name:'زیان روی همان نمونهٔ آموزش',color:colors[0],data:values}],marker:values.at(-1)});
            lab.setCode({w,v,x,target,rate,steps});
        }
        draw();
        U.responsive(lab.stage,draw);
    }

    function inspect(parent) {
        const lab=make(parent,'inspection','کالبدشکافی مدل آموزش‌دیدهٔ ارقام','نمونه از مجموعهٔ آزمون خوانده می‌شود و با وزن‌های مدل محاسبه می‌شود. حذف یک واحد پنهان فقط مسیر همین پیش‌بینی را تغییر می‌دهد.');
        const models=window.PRO_MODELS;
        let key='mnist',index=0,dropped=-1;
        const sampleSets={};
        for(const [name,model] of Object.entries(models)) {
            sampleSets[name]=sequence(10,label=>model.samples.findIndex(sample=>sample.label===label)).filter(i=>i>=0);
        }
        U.select(lab.controls,'مدل رقم',[['mnist','MNIST · ۲۸×۲۸'],['optdigits','Optdigits · ۳۲×۳۲']],key,k=>{key=k;draw();});
        U.select(lab.controls,'رقم آزمون',sequence(10,i=>[String(i),String(i)]),'0',i=>{index=Number(i);draw();});
        U.slider(lab.controls,'خاموش کردن واحد اول (−۱: هیچ‌کدام)',-1,63,1,dropped,i=>{dropped=i;draw();});
        function draw(){
            const model=models[key], sample=model.samples[sampleSets[key][index]??0], result=M.forward(model,sample.pixels);
            const after=result.layers[0].values.slice();
            if(dropped>=0) after[dropped]=0;
            const hidden=model.layers[1].w.map((row,j)=>Math.max(0,M.dot(row,after)+model.layers[1].b[j]));
            const changed=M.softmax(model.layers[2].w.map((row,j)=>M.dot(row,hidden)+model.layers[2].b[j]));
            U.metrics(lab.metrics,[['برچسب آزمون',sample.label],['پیش‌بینی اصلی',M.argmax(result.probabilities)],
                ['پس از مداخله',M.argmax(changed)],['ReLU فعال در لایهٔ اول',after.filter(t=>t>0).length]]);
            lab.stage.replaceChildren();
            const panels=U.element(lab.stage,'div',null,'nw-figures');
            U.heat(panels,M.matrix(model.side,model.side,(y,x)=>sample.pixels[y*model.side+x]/255),'نمونهٔ واقعی آزمون');
            const scale=Math.max(.001,...result.layers[0].values);
            U.heat(panels,M.matrix(8,8,(y,x)=>after[y*8+x]/scale),'۶۴ واحد پنهان · چیدمان نمایشی');
            U.bars(lab.stage,changed.map((p,i)=>[String(i),100*p,i===M.argmax(changed)?colors[2]:colors[0]]),0,100,'احتمال کلاس‌ها پس از مداخله، درصد');
            // Include the actual sample and weights so that the exported exercise reproduces this view.
            lab.setCode({pixel_values:sample.pixels,layers:model.layers,dropped});
        }
        draw();
    }

    function mount(workshop) {
        const section=workshop.querySelector('#nw-labs');
        for(const fn of [neuron,boundary,xorLab,architecture,convolution,pooling,gradients,inspect]) fn(section);
    }

    window.NWLabs={mount};
})();
