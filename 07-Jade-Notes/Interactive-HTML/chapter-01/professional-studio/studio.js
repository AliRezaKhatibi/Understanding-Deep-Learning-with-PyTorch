/* آکادمی رویش AI · XVARNA — native-resolution chapter 01 studios */
(()=>{'use strict';
const $=(el,s)=>el.querySelector(s), el=(p,t,cls,txt)=>{const a=document.createElement(t);if(cls)a.className=cls;if(txt!==undefined)a.textContent=txt;p.append(a);return a}, clamp=(x,a,b)=>Math.max(a,Math.min(b,x)), fmt=x=>typeof x==='number'?(Number.isFinite(x)?Number(x.toFixed(4)).toString():'تعریف‌نشده'):String(x), sum=a=>a.reduce((s,x)=>s+x,0), mean=a=>sum(a)/a.length, sigmoid=x=>1/(1+Math.exp(-x));
function button(p,label,fn){const b=el(p,'button','',label);b.type='button';b.onclick=fn;return b}
function select(p,label,opts,fn){const l=el(p,'label','',label),s=el(l,'select');s.setAttribute('aria-label',label);for(const [v,t] of opts){const o=el(s,'option','',t);o.value=v}s.onchange=()=>fn(s.value);return s}
function slider(p,label,min,max,step,value,fn){const l=el(p,'label','',label),out=el(l,'output','',value),s=el(l,'input');s.type='range';s.setAttribute('aria-label',label);s.min=min;s.max=max;s.step=step;s.value=value;s.oninput=()=>{out.textContent=s.value;fn(+s.value)};return s}
function metrics(p,values){p.replaceChildren();for(const [a,b] of values){const d=el(p,'div');el(d,'small','',a);el(d,'strong','',fmt(b))}}
function panel(p,title,desc){const s=el(p,'section','pro');el(s,'div','pro-kicker','XVARNA · INTERACTIVE SCIENCE STUDIO');el(s,'h3','',title);el(s,'p','',desc);return s}
function save(blob,name){const u=URL.createObjectURL(blob),a=document.createElement('a');a.href=u;a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(u),1000)}
function png(c,n){c.toBlob(b=>{if(b)save(b,n)},'image/png')}
function can(p,w,h,label,draw=false){let c=el(p,'canvas',draw?'draw':'');c.width=w;c.height=h;c.setAttribute('aria-label',label);return c}
function point(c,e){let r=c.getBoundingClientRect();return [clamp(Math.floor((e.clientX-r.left)*c.width/r.width),0,c.width-1),clamp(Math.floor((e.clientY-r.top)*c.height/r.height),0,c.height-1)]}
function pointer(c,on,move=true){let active=false,last=null;c.addEventListener('pointerdown',e=>{e.preventDefault();active=true;last=point(c,e);c.setPointerCapture(e.pointerId);on(...last,true,true)});c.addEventListener('pointermove',e=>{if(!active||!move)return;let p=point(c,e),dx=p[0]-last[0],dy=p[1]-last[1],n=Math.max(Math.abs(dx),Math.abs(dy),1);for(let j=1;j<=n;j++)on(Math.round(last[0]+dx*j/n),Math.round(last[1]+dy*j/n),false,j===n);last=p});for(const t of ['pointerup','pointercancel','lostpointercapture'])c.addEventListener(t,()=>{active=false;last=null})}
const V=(name,label,min,max,step,initial)=>({name,label,min,max,step,initial});
const F=(title,desc,vars,formula,calc)=>({title,desc,vars,formula,calc});
// Formula placeholders are individual editable MathML tokens. Numerical examples are explicit independent exercises.
const C={
'lab-rule':F('مرز تصمیم داده‌محور','مرز میانی فقط در صورت جدایی دو گروه، آموزش را بدون خطا جدا می‌کند.',[V('a','بیشترین مقدار گروه A',0,50,1,27),V('b','کمترین مقدار گروه B',0,50,1,31),V('x','نمونه آزمون',0,50,1,29)],'τ = ( {a} + {b} ) / 2 ; x = {x}',v=>[['مرز τ',(v.a+v.b)/2],['کلاس',v.x>=(v.a+v.b)/2?'B':'A'],['جدایی',v.a<v.b?'بله':'تضمین نمی‌شود']]),
'lab-reg':F('رگرسیون و باقیمانده','چهار نمونه مستقل آموزشی: (1,3)، (2,5)، (3,7)، (4,9).',[V('w','وزن',-3,5,.1,2),V('b','بایاس',-5,10,.1,1),V('x','ورودی',0,10,.1,3)],'ŷ = {w} × {x} + {b}',v=>[['پیش‌بینی',v.w*v.x+v.b],['MSE',mean([1,2,3,4].map(x=>(2*x+1-v.w*x-v.b)**2))],['MAE',mean([1,2,3,4].map(x=>Math.abs(2*x+1-v.w*x-v.b)))] ]),
'lab-cls':F('سیگموید و تصمیم','احتمال مدل و آستانه را جداگانه تغییر دهید.',[V('w','وزن',-4,4,.1,1.5),V('x','ورودی',-5,5,.1,1),V('b','بایاس',-5,5,.1,0),V('t','آستانه',.05,.95,.05,.5)],'z = {w} × {x} + {b} ; p = σ(z) ; τ = {t}',v=>{let p=sigmoid(v.w*v.x+v.b);return [['z',v.w*v.x+v.b],['p',p],['تصمیم',+(p>=v.t)],['BCE برای y=1',-Math.log(p)]]}),
'lab-cluster':F('فاصله و تخصیص خوشه','مثال تک‌بعدی برای فهم انتساب نزدیک‌ترین مرکز.',[V('x','نمونه',-5,5,.1,1),V('a','مرکز A',-5,5,.1,-2),V('b','مرکز B',-5,5,.1,2)],'dA = | {x} − {a} | ; dB = | {x} − {b} |',v=>[['dA',Math.abs(v.x-v.a)],['dB',Math.abs(v.x-v.b)],['خوشه',Math.abs(v.x-v.a)===Math.abs(v.x-v.b)?'تساوی':Math.abs(v.x-v.a)<Math.abs(v.x-v.b)?'A':'B']]),
'lab-mask':F('هندسه ماسک','پوشش برای تصویر H×W؛ صحت به مرجع نیاز دارد.',[V('h','ارتفاع',1,100,1,32),V('w','عرض',1,100,1,32),V('a','پیکسل منتخب',0,10000,1,256)],'coverage = {a} / ( {h} × {w} )',v=>[['کل پیکسل',v.h*v.w],['پوشش',v.a<=v.h*v.w?fmt(100*v.a/(v.h*v.w))+'%':'نامعتبر']]),
'lab-gen':F('مخلوط دو توزیع','هر مؤلفه در این مثال واریانس یک دارد.',[V('p','وزن',0,1,.05,.5),V('a','میانگین A',-5,5,.1,-2),V('b','میانگین B',-5,5,.1,2)],'μ = {p} × {a} + ( 1 − {p} ) × {b}',v=>[['میانگین',v.p*v.a+(1-v.p)*v.b],['واریانس',1+v.p*(1-v.p)*(v.a-v.b)**2]]),
'lab-inpaint':F('ترمیم عددی با همسایه‌ها','این گام میانگین‌گیری است؛ مدل مولد آموزش‌دیده نیست.',[V('a','بالا',0,255,1,100),V('b','پایین',0,255,1,140),V('c','چپ',0,255,1,80),V('d','راست',0,255,1,160)],'Î = ( {a} + {b} + {c} + {d} ) / 4',v=>[['شدت بازسازی',(v.a+v.b+v.c+v.d)/4],['دامنه',Math.max(v.a,v.b,v.c,v.d)-Math.min(v.a,v.b,v.c,v.d)]]),
'lab-latent':F('درون‌یابی نهفته','A=(0,2) و B=(4,6). مسیر خطی الزاماً مسیر طبیعی داده نیست.',[V('t','ضریب درون‌یابی',0,1,.01,.5)],'z = ( 1 − {t} ) A + {t} B',v=>[['z₁',4*v.t],['z₂',2+4*v.t],['فاصله از A',Math.sqrt(32)*v.t]]),
'lab-rl':F('بازده تنزیل‌شده','دو حرکت با پاداش −۱ و پاداش پایان R.',[V('g','تنزیل γ',0,1,.05,.9),V('r','پاداش نهایی',0,20,1,10)],'G = −1 − {g} + {g} ^ 2 × {r}',v=>[['بازده سه‌گامی',-1-v.g+v.g**2*v.r],['بازده چهارگامی',-1-v.g-v.g**2+v.g**3*v.r]]),
'lab-shift':F('فاصله توزیع‌ها','KL جهت‌دار بین N(0,1) و N(μ,σ²).',[V('m','میانگین μ',-4,4,.1,1),V('s','انحراف معیار σ',.25,3,.05,1)],'KL = ln( {s} ) + ( 1 + {m} ^ 2 ) / ( 2 × {s} ^ 2 ) − 0.5',v=>[['KL',Math.log(v.s)+(1+v.m**2)/(2*v.s**2)-.5],['Δμ',Math.abs(v.m)]]),
'lab-neuron':F('نورون و فعال‌سازی','مقدار پیش‌فعال‌سازی و مشتق سیگموید را مشاهده کنید.',[V('w','وزن',-3,3,.1,1.5),V('x','ورودی',-4,4,.1,1),V('b','بایاس',-3,3,.1,0)],'z = {w} × {x} + {b}',v=>{let z=v.w*v.x+v.b,s=sigmoid(z);return [['z',z],['ReLU',Math.max(0,z)],['Sigmoid',s],['σ′',s*(1-s)]]}),
'lab-gd':F('مسیر گرادیان کاهشی','تابع L(w)=(w−2)²؛ نرخ بین صفر و یک همگراست.',[V('w','وزن اولیه',-5,5,.1,-2),V('e','نرخ η',0,1.5,.05,.2),V('k','تعداد گام',0,20,1,5)],'wₖ = 2 + ( {w} − 2 ) × ( 1 − 2 × {e} ) ^ {k}',v=>{let w=2+(v.w-2)*(1-2*v.e)**v.k;return [['wₖ',w],['L',(w-2)**2],['وضعیت',v.e>0&&v.e<1?'همگرا':v.e===0?'ثابت':v.e===1?'نوسانی':'واگرا مگر نقطه ثابت']]}),
'lab-split':F('تقسیم مستقل داده','نسبت‌ها در مثال حاضر مجموعاً حداکثر ۱۰۰ درصد هستند.',[V('n','کل نمونه‌ها',20,1000,10,100),V('t','درصد آموزش',40,80,5,60),V('v','درصد اعتبارسنجی',5,20,5,20)],'Ntest = {n} − floor( {n} × {t} / 100 ) − floor( {n} × {v} / 100 )',v=>{let t=Math.floor(v.n*v.t/100),a=Math.floor(v.n*v.v/100);return [['آموزش',t],['اعتبارسنجی',a],['آزمون',v.n-t-a]]}),
'lab-overfit':F('پیچیدگی و تعداد پارامتر','مدل چندجمله‌ای یک‌متغیره درجه d، دارای d+1 ضریب است.',[V('d','درجه',1,20,1,3),V('n','نمونه',2,100,1,12)],'ρ = ( {d} + 1 ) / {n}',v=>[['پارامتر',v.d+1],['نسبت', (v.d+1)/v.n],['شناسایی یکتا',v.d+1>v.n?'کم‌تعیین':'وابسته به رتبه']]),
'lab-token':F('توزیع توکن و دما','احتمال پایه 0.5، 0.3، 0.2؛ خروجی نرمال‌شده است.',[V('t','دما',.1,3,.1,1)],'pᵢ = qᵢ ^ ( 1 / {t} ) / Σ qⱼ ^ ( 1 / {t} )',v=>{let a=[.5,.3,.2].map(x=>x**(1/v.t)),s=sum(a),p=a.map(x=>x/s);return [['p₀',p[0]],['p₁',p[1]],['p₂',p[2]],['آنتروپی',-sum(p.map(x=>x*Math.log(x)))]]}),
'lab-network':F('ساختار شبکه و تعداد پارامتر','شبکه کاملاً متصل با L لایه پنهان هم‌عرض.',[V('d','ورودی',1,12,1,2),V('w','عرض',1,20,1,4),V('l','عمق پنهان',1,8,1,2),V('o','خروجی',1,10,1,1)],'P = {w} × ( {d} + 1 ) + ( {l} − 1 ) × {w} × ( {w} + 1 ) + {o} × ( {w} + 1 )',v=>[['لایه اول',v.w*(v.d+1)],['میانی',(v.l-1)*v.w*(v.w+1)],['خروجی',v.o*(v.w+1)],['مجموع',v.w*(v.d+1)+(v.l-1)*v.w*(v.w+1)+v.o*(v.w+1)]]),
'lab-depth':F('مدل هندسی دوربین','تقریب سوراخ‌سوزنی برای جسم عمود بر محور دید.',[V('f','فاصله کانونی پیکسل',100,1500,50,500),V('h','ارتفاع جسم متر',.5,4,.1,1.7),V('z','عمق متر',1,20,.5,3)],'hpx = {f} × {h} / {z}',v=>[['ارتفاع پیکسلی',v.f*v.h/v.z],['عمق معکوس',1/v.z]]),
'real-iris':F('رابطه دو ویژگی Iris','انتخاب ویژگی‌های واقعی از ۱۵۰ مشاهده؛ ۰ طول کاسبرگ، ۱ عرض کاسبرگ، ۲ طول گلبرگ، ۳ عرض گلبرگ.',[V('a','ویژگی X',0,3,1,2),V('b','ویژگی Y',0,3,1,3)],'r = corr( X[ {a} ] , X[ {b} ] )',v=>{let data=window.PRO_ASSETS.iris,x=data.map(r=>r[v.a]),y=data.map(r=>r[v.b]),a=mean(x),b=mean(y),xx=sum(x.map(z=>(z-a)**2)),yy=sum(y.map(z=>(z-b)**2)),xy=sum(x.map((z,j)=>(z-a)*(y[j]-b)));return [['نمونه',x.length],['Pearson',xx&&yy?xy/Math.sqrt(xx*yy):'تعریف‌نشده'],['شیب',xx?xy/xx:'تعریف‌نشده']]}),
'real-digits':F('نرم‌ماکس در یک مثال کوچک','مثال مستقل سه‌کلاسه برای فهم تبدیل logits به احتمال؛ مدل واقعی ده کلاس دارد.',[V('a','logit اول',-5,5,.1,2),V('b','logit دوم',-5,5,.1,1),V('c','logit سوم',-5,5,.1,0)],'p₁ = exp( {a} ) / ( exp( {a} ) + exp( {b} ) + exp( {c} ) )',v=>{let a=[v.a,v.b,v.c].map(Math.exp),s=sum(a);return a.map((x,i)=>['p'+(i+1),x/s])}),
'real-pixel':F('رنگ و روشنایی','تبدیل RGB به شدت خاکستری با ضرایب BT.601 تقریبی.',[V('r','قرمز R',0,255,1,180),V('g','سبز G',0,255,1,100),V('b','آبی B',0,255,1,40)],'Y = 0.299 × {r} + 0.587 × {g} + 0.114 × {b}',v=>[['Y',.299*v.r+.587*v.g+.114*v.b],['R/255',v.r/255],['G/255',v.g/255],['B/255',v.b/255]]),
'real-coins':F('IoU و Dice','برای تصویر ۱۰۰ پیکسلی، اشتراک باید با اندازه مجموعه‌ها سازگار باشد.',[V('a','مساحت A',0,100,1,60),V('b','مساحت B',0,100,1,50),V('s','اشتراک',0,100,1,30)],'IoU = {s} / ( {a} + {b} − {s} )',v=>{if(v.s>Math.min(v.a,v.b)||v.s<Math.max(0,v.a+v.b-100))return [['IoU','اشتراک نامعتبر'],['Dice','اشتراک نامعتبر']];let u=v.a+v.b-v.s;return [['IoU',u?v.s/u:'تعریف‌نشده'],['Dice',v.a+v.b?2*v.s/(v.a+v.b):'تعریف‌نشده']]}),
'real-restore':F('خطای ترمیم','نمونه مستقل یک پیکسل، نه خطای کل عکس.',[V('a','مقدار حقیقت',0,255,1,120),V('b','مقدار بازسازی',0,255,1,100)],'E = ( {a} − {b} ) ^ 2',v=>[['خطای مطلق',Math.abs(v.a-v.b)],['خطای مربع',(v.a-v.b)**2],['خطای مربع نرمال',((v.a-v.b)/255)**2]]),
'real-light':F('نور و اشباع','تبدیل خطی کنترل‌شده با محدودسازی به دامنه تصویر.',[V('i','شدت',0,255,1,180),V('a','ضریب نور',0,3,.05,1),V('b','افست',-100,100,5,0)],'I′ = clip( {a} × {i} + {b} , 0 , 255 )',v=>[['قبل از clip',v.a*v.i+v.b],['پس از clip',clamp(v.a*v.i+v.b,0,255)],['اشباع',v.a*v.i+v.b>255?'بالا':v.a*v.i+v.b<0?'پایین':'ندارد']])};

const mi=x=>'<mi>'+x+'</mi>',mo=x=>'<mo>'+x+'</mo>',mn=x=>'<mn>'+x+'</mn>',row=x=>'<mrow>'+x+'</mrow>',frac=(a,b)=>'<mfrac>'+row(a)+row(b)+'</mfrac>',pow=(a,b)=>'<msup>'+row(a)+row(b)+'</msup>',sub=(a,b)=>'<msub>'+row(a)+row(b)+'</msub>',P=k=>'<mn data-pro-param="'+k+'"></mn>',E=mo('='),A=mo('+'),D=mo('−'),X=mo('×'),N=mn,par=x=>mo('(')+x+mo(')'),abs=x=>mo('|')+x+mo('|'),call=(f,x)=>mi(f)+par(x),S=mo('∑');
const T={
'lab-rule':mi('τ')+E+frac(P('a')+A+P('b'),N(2))+mo(';')+mi('x')+E+P('x'),
'lab-reg':mi('ŷ')+E+P('w')+X+P('x')+A+P('b'),
'lab-cls':mi('z')+E+P('w')+X+P('x')+A+P('b')+mo(';')+mi('p')+E+frac(N(1),N(1)+A+pow(mi('e'),D+mi('z')))+mo(';')+mi('τ')+E+P('t'),
'lab-cluster':sub(mi('d'),mi('A'))+E+abs(P('x')+D+P('a'))+mo(';')+sub(mi('d'),mi('B'))+E+abs(P('x')+D+P('b')),
'lab-mask':mi('coverage')+E+frac(P('a'),P('h')+X+P('w')),
'lab-gen':mi('μ')+E+P('p')+X+P('a')+A+par(N(1)+D+P('p'))+X+P('b'),
'lab-inpaint':mi('Î')+E+frac(P('a')+A+P('b')+A+P('c')+A+P('d'),N(4)),
'lab-latent':mi('z')+E+par(N(1)+D+P('t'))+mi('A')+A+P('t')+mi('B'),
'lab-rl':mi('G')+E+D+N(1)+D+P('g')+A+pow(P('g'),N(2))+X+P('r'),
'lab-shift':mi('KL')+E+call('ln',P('s'))+A+frac(N(1)+A+pow(P('m'),N(2)),N(2)+X+pow(P('s'),N(2)))+D+N('0.5'),
'lab-neuron':mi('z')+E+P('w')+X+P('x')+A+P('b'),
'lab-gd':sub(mi('w'),mi('k'))+E+N(2)+A+par(P('w')+D+N(2))+X+pow(par(N(1)+D+N(2)+X+P('e')),P('k')),
'lab-split':sub(mi('N'),mi('test'))+E+P('n')+D+mo('⌊')+frac(P('n')+X+P('t'),N(100))+mo('⌋')+D+mo('⌊')+frac(P('n')+X+P('v'),N(100))+mo('⌋'),
'lab-overfit':mi('ρ')+E+frac(P('d')+A+N(1),P('n')),
'lab-token':sub(mi('p'),mi('i'))+E+frac(pow(sub(mi('q'),mi('i')),frac(N(1),P('t'))),S+pow(sub(mi('q'),mi('j')),frac(N(1),P('t')))),
'lab-network':mi('P')+E+P('w')+X+par(P('d')+A+N(1))+A+par(P('l')+D+N(1))+X+P('w')+X+par(P('w')+A+N(1))+A+P('o')+X+par(P('w')+A+N(1)),
'lab-depth':sub(mi('h'),mi('px'))+E+frac(P('f')+X+P('h'),P('z')),
'real-iris':mi('r')+E+call('corr',sub(mi('X'),P('a'))+mo(',')+sub(mi('X'),P('b'))),
'real-digits':sub(mi('p'),N(1))+E+frac(pow(mi('e'),P('a')),pow(mi('e'),P('a'))+A+pow(mi('e'),P('b'))+A+pow(mi('e'),P('c'))),
'real-pixel':mi('Y')+E+N('0.299')+X+P('r')+A+N('0.587')+X+P('g')+A+N('0.114')+X+P('b'),
'real-coins':mi('IoU')+E+frac(P('s'),P('a')+A+P('b')+D+P('s')),
'real-restore':mi('E')+E+pow(par(P('a')+D+P('b')),N(2)),
'real-light':mi('I′')+E+call('clip',P('a')+X+P('i')+A+P('b')+mo(',')+N(0)+mo(',')+N(255))};
const isNumber = Number.isFinite;
const chartNumber = value => String(Number(value.toPrecision(5)));
const CHART_COLORS = ['#e36a60', '#40b98b', '#62a5ef', '#e3bf68'];
const CHANNELS = ['R', 'G', 'B', 'Y'];

function interactivePlot(panel, controls, label, {bars = false, cumulative = false} = {}) {
    const canvas = can(panel, 600, 230, label);
    canvas.className = 'pro-interactive-plot';
    canvas.dir = 'ltr';
    canvas.tabIndex = 0;
    const readout = el(panel, 'output', 'pro-plot-readout');
    readout.dir = 'auto';
    canvas.setAttribute('aria-description', 'نقطه‌ها را با کلیدهای چپ و راست یا لمس بررسی کنید.');
    let data = null, layout = null, detail = null;
    let type = 'line', log = false, zoom = 1, position = .5;
    const types = [['line','خطی'], ['points','نقطه‌ای'], ['area','سطحی']];
    if (bars) types.push(['bars','ستونی']);
    if (cumulative) types.push(['cdf','تجمعی']);
    select(controls, 'نمای نمودار', types, value => {
        type = value;
        detail = null;
        render();
    });
    const scaleInput = select(controls, 'مقیاس عمودی', [['linear','خطی'], ['symlog','لگاریتمی متقارن']], value => {
        log = value === 'symlog';
        render();
    });
    const zoomInput = select(controls, 'بزرگ‌نمایی محور افقی', [['1','۱×'],['2','۲×'],['4','۴×'],['8','۸×']], value => {
        zoom = Number(value);
        positionInput.disabled = zoom === 1;
        detail = null;
        render();
    });
    const positionInput = slider(controls, 'جابجایی افقی', 0, 100, 1, 50, value => {
        position = value / 100;
        detail = null;
        render();
    });
    positionInput.dir = 'ltr';
    positionInput.disabled = true;
    button(controls, 'بازنشانی نما', () => {
        zoomInput.value = '1';
        zoom = 1;
        positionInput.value = '50';
        positionInput.dispatchEvent(new Event('input'));
        positionInput.disabled = true;
        scaleInput.value = 'linear';
        log = false;
        render();
    });

    function render() {
        const {width, height} = canvas.getBoundingClientRect();
        if (!data || width < 100 || height < 80) return;
        const ratio = window.devicePixelRatio || 1;
        const pixelsWide = Math.round(ratio * width), pixelsHigh = Math.round(ratio * height);
        if (canvas.width !== pixelsWide) canvas.width = pixelsWide;
        if (canvas.height !== pixelsHigh) canvas.height = pixelsHigh;
        const ctx = canvas.getContext('2d');
        ctx.setTransform(ratio, 0, 0, ratio, 0, 0);
        ctx.direction = 'ltr';
        ctx.font = '12px system-ui, sans-serif';
        ctx.textBaseline = 'middle';
        ctx.fillStyle = '#142b24';
        ctx.fillRect(0, 0, width, height);
        const {domain, series, current, xLabel, yLabel} = data;
        const isCumulative = type === 'cdf';
        const curves = series.filter(s => !s.hidden).map(s => {
            if (!isCumulative) return s;
            let total = 0;
            const count = sum(s.points.map(([, y]) => y));
            return {...s, points:s.points.map(([x, y]) => [x, 100 * (total += y) / (count || 1)])};
        });
        const values = curves.flatMap(s => s.points.map(([, y]) => y)).filter(isNumber);
        const plotted = isNumber(current?.[1]) ? values.concat(current[1]) : values;
        const baseSpan = domain[1] - domain[0];
        const spanX = baseSpan / zoom;
        const minX = domain[0] + (baseSpan - spanX) * position;
        const maxX = minX + spanX;
        const axisY = isCumulative ? 'درصد تجمعی' : yLabel;
        const transform = log ? y => Math.sign(y) * Math.log1p(Math.abs(y)) : y => y;
        const inverse = log ? y => Math.sign(y) * Math.expm1(Math.abs(y)) : y => y;
        layout = null;
        if (!plotted.length) {
            ctx.fillStyle = '#e2eee7';
            ctx.textAlign = 'center';
            ctx.fillText('دادهٔ عددی برای این نما در دسترس نیست.', width / 2, height / 2, width - 18);
            readout.textContent = 'دادهٔ عددی در دسترس نیست.';
            return;
        }
        let lo = data.zero ? Math.min(0, ...plotted) : Math.min(...plotted);
        let hi = isCumulative ? 100 : Math.max(...plotted);
        if (hi === lo) {
            const pad = Math.abs(lo) * .05 || 1;
            if (!data.zero) lo -= pad;
            hi += pad;
        }
        lo = transform(lo);
        hi = transform(hi);
        const inset = (hi - lo) * .05;
        if (!data.zero) lo -= inset;
        if (!isCumulative) hi += inset;
        const yTicks = Array.from({length:5}, (_, i) => lo + (hi - lo) * i / 4);
        const left = 12 + Math.max(...yTicks.map(y => ctx.measureText(chartNumber(inverse(y))).width));
        const right = width - 16, top = 23, bottom = height - 33;
        const px = x => left + (x - minX) / spanX * (right - left);
        const py = y => bottom - (transform(y) - lo) / (hi - lo) * (bottom - top);
        const tickCount = width < 360 ? 3 : 5;
        const xTicks = data.integerX
            ? [...new Set(Array.from({length: tickCount}, (_, i) =>
                Math.round(Math.ceil(minX) + (Math.floor(maxX) - Math.ceil(minX)) * i / (tickCount - 1))))]
                .filter(x => x >= minX && x <= maxX)
            : Array.from({length: tickCount}, (_, i) => minX + spanX * i / (tickCount - 1));
        layout = {left, right, px, curves, minX, maxX};
        ctx.textAlign = 'right';
        for (const tick of yTicks) {
            const y = inverse(tick), yy = py(y);
            ctx.strokeStyle = '#94a79e55';
            ctx.beginPath();
            ctx.moveTo(left, yy);
            ctx.lineTo(right, yy);
            ctx.stroke();
            ctx.fillStyle = '#e2eee7';
            ctx.fillText(chartNumber(y), left - 6, yy);
        }
        ctx.textAlign = 'center';
        for (const x of xTicks) {
            const text = chartNumber(x);
            const half = ctx.measureText(text).width / 2;
            ctx.fillText(text, clamp(px(x), half + 4, width - half - 4), bottom + 12);
        }
        ctx.fillText(xLabel, (left + right) / 2, height - 7, right - left);
        ctx.textAlign = 'left';
        ctx.fillText(axisY, left, 10, right - left);
        const baseline = py(clamp(0, inverse(lo), inverse(hi)));
        ctx.save();
        ctx.beginPath();
        ctx.rect(left - 4, top - 4, right - left + 8, bottom - top + 8);
        ctx.clip();
        for (const {color, points} of curves) {
            ctx.strokeStyle = ctx.fillStyle = color;
            ctx.lineWidth = 2;
            if (type === 'points' || type === 'bars') {
                const barWidth = clamp((right - left) / Math.max(1, (points.length - 1) / zoom) * .75, 1, 22);
                for (const [x, y] of points) {
                    if (!isNumber(y)) continue;
                    if (type === 'bars') ctx.fillRect(px(x) - barWidth / 2, py(y), barWidth, baseline - py(y));
                    else {
                        ctx.beginPath();
                        ctx.arc(px(x), py(y), 2.4, 0, 2 * Math.PI);
                        ctx.fill();
                    }
                }
            } else {
                let first = null, last = null;
                function finish() {
                    if (!first) return;
                    ctx.stroke();
                    if (type === 'area') {
                        ctx.lineTo(px(last[0]), baseline);
                        ctx.lineTo(px(first[0]), baseline);
                        ctx.globalAlpha = .18;
                        ctx.fill();
                        ctx.globalAlpha = 1;
                    }
                    if (first === last) ctx.fillRect(px(first[0]) - 2, py(first[1]) - 2, 4, 4);
                    first = last = null;
                }
                for (const item of points) {
                    const [x, y] = item;
                    if (!isNumber(y)) {
                        finish();
                        continue;
                    }
                    if (!first) {
                        first = item;
                        ctx.beginPath();
                        ctx.moveTo(px(x), py(y));
                    } else {
                        if (isCumulative) ctx.lineTo(px(x), py(last[1]));
                        ctx.lineTo(px(x), py(y));
                    }
                    last = item;
                }
                finish();
            }
        }
        if (detail !== null) {
            const x = px(detail);
            ctx.strokeStyle = '#e2eee7a0';
            ctx.beginPath();
            ctx.moveTo(x, top);
            ctx.lineTo(x, bottom);
            ctx.stroke();
        }
        if (isNumber(current?.[1])) {
            ctx.fillStyle = '#e3bf68';
            ctx.beginPath();
            ctx.arc(px(current[0]), py(current[1]), 4.5, 0, 2 * Math.PI);
            ctx.fill();
        }
        ctx.restore();
        const selected = detail === null ? current?.[0] : detail;
        const readings = detail === null
            ? (isNumber(current?.[1]) ? [[axisY, current[1]]] : [])
            : curves.flatMap(s => {
                const value = s.points.find(([x]) => x === detail)?.[1];
                return isNumber(value) ? [[s.label, value]] : [];
            });
        const parts = readings.map(([name, value]) => name + ' = ' + chartNumber(value) + (isCumulative ? '%' : ''));
        readout.textContent = parts.length ? xLabel + ' = ' + chartNumber(selected) + ' | ' + parts.join(' · ') :
            'برای خواندن مقدار، نقطه‌ای از نمودار را انتخاب کنید.';
    }

    function inspect(event) {
        if (!layout) return;
        const {left, right, px, curves, minX, maxX} = layout;
        const points = curves[0]?.points.filter(([x]) => x >= minX && x <= maxX) || [];
        if (!points.length) return;
        if (event.type === 'keydown') {
            if (event.key !== 'ArrowLeft' && event.key !== 'ArrowRight' && event.key !== 'Escape') return;
            event.preventDefault();
            let index = points.findIndex(([x]) => x === (detail ?? data.current?.[0]));
            if (event.key === 'Escape') detail = null;
            else detail = points[clamp(index + (event.key === 'ArrowLeft' ? -1 : 1), 0, points.length - 1)][0];
        } else {
            const at = event.clientX - canvas.getBoundingClientRect().left;
            if (at < left - 4 || at > right + 4) return;
            detail = points.reduce((nearest, [x]) => Math.abs(px(x) - at) < Math.abs(px(nearest) - at) ? x : nearest, points[0][0]);
        }
        render();
    }
    canvas.addEventListener('pointermove', inspect);
    canvas.addEventListener('click', inspect);
    canvas.addEventListener('keydown', inspect);
    canvas.addEventListener('pointerleave', () => {
        detail = null;
        render();
    });
    new ResizeObserver(render).observe(canvas);
    return {
        update(next) {
            data = next;
            detail = null;
            render();
        },
    };
}

function sensitivityValue(value) {
    return typeof value === 'string' && value.endsWith('%') ? Number(value.slice(0, -1)) : value;
}

function sensitivityData(config, values, key, output, label, current) {
    const spec = config.vars.find(v => v.name === key);
    const steps = Math.round((spec.max - spec.min) / spec.step);
    const intervals = Math.min(steps, 255);
    const xs = new Set([values[key]]);
    for (let i = 0; i <= intervals; i++) {
        const offset = Math.round(i * steps / intervals) * spec.step;
        xs.add(Number((spec.min + offset).toFixed(10)));
    }
    return {
        domain: [spec.min, spec.max],
        xLabel: key,
        integerX: Number.isInteger(spec.step) && Number.isInteger(spec.min),
        yLabel: label,
        current: [values[key], sensitivityValue(current)],
        series: [{
            label,
            color:'#64cba7',
            points: [...xs].sort((a,b) => a-b).map(x => [
                x, sensitivityValue(config.calc({...values,[key]:x})[output]?.[1]),
            ]),
        }],
    };
}

function equation(p,c,id){const a=panel(p,c.title,c.desc),hint=el(a,'p','pro-source','روی هر پارامتر رنگی در خود معادله کلیک کنید؛ مقدار، رابطه و نتیجه هم‌زمان تغییر می‌کنند. این یک مثال مستقل از آزمایش قبلی است.');let vals=Object.fromEntries(c.vars.map(v=>[v.name,v.initial]));const e=el(a,'div','pro-equation'),pop=el(a,'div','pro-pop');pop.hidden=true;const m=el(a,'div','pro-metrics'),ctrl=el(a,'div','pro-controls'),saved=el(a,'div','pro-status');let ins={},records=[],chartKey=c.vars[0].name,chartOut=0;const showTopic = window.CHAPTER01_TEACHING?.mount(a,id);const plot=el(a,'div','pro-pane');el(plot,'h4','','نمودار حساسیت خروجی به پارامتر');const plotCtrl=el(plot,'div','pro-controls');select(plotCtrl,'پارامتر محور افقی',c.vars.map(v=>[v.name,v.label]),v=>{chartKey=v;update()});
const initial = c.calc(vals);
const numeric = initial.flatMap(([label, value], i) => isNumber(sensitivityValue(value)) ? [[String(i), label]] : []);
if (numeric.length) {
    chartOut = Number(numeric[0][0]);
    select(plotCtrl,'خروجی محور عمودی',numeric,v=>{chartOut=Number(v);update()});
}
const chart = interactivePlot(plot, plotCtrl, 'نمودار حساسیت محاسبه');
const ns='http://www.w3.org/1998/Math/MathML';function update(){e.replaceChildren();let math=document.createElementNS(ns,'math');math.setAttribute('display','block');math.setAttribute('dir','ltr');let row=document.createElementNS(ns,'mrow');math.append(row);row.innerHTML=T[id];for(let t of row.querySelectorAll('[data-pro-param]')){let k=t.dataset.proParam;t.textContent=fmt(vals[k]);t.dataset.var=k;t.setAttribute('tabindex','0');t.setAttribute('role','button');t.setAttribute('aria-label',c.vars.find(v=>v.name===k).label+' '+fmt(vals[k]));t.onclick=()=>open(k);t.onkeydown=ev=>{if(ev.key==='Enter'||ev.key===' '){ev.preventDefault();open(k)}}}e.append(math);const result = c.calc(vals);
metrics(m, result);
showTopic?.(vals,result);
const [label, value] = initial[chartOut];
const axis = typeof value === 'string' && value.endsWith('%') ? label + ' (%)' : label;
chart.update(sensitivityData(c, vals, chartKey, chartOut, axis, result[chartOut]?.[1]));}
function set(k,x){let v=c.vars.find(v=>v.name===k);if(!Number.isFinite(x))return;vals[k]=Number((v.min + Math.round((clamp(x,v.min,v.max)-v.min)/v.step)*v.step).toFixed(10));ins[k].value=vals[k];ins[k].dispatchEvent(new Event('pro-sync'));update()}
function open(k){let v=c.vars.find(v=>v.name===k);pop.hidden=false;pop.replaceChildren();el(pop,'strong','',v.label+' ('+k+')');let n=el(pop,'input');n.type='number';n.min=v.min;n.max=v.max;n.step=v.step;n.value=vals[k];n.oninput=()=>{if(n.value!=='')set(k,+n.value)};button(pop,'بستن',()=>pop.hidden=true);n.focus();n.select()}
for(const v of c.vars){let input=slider(ctrl,v.label+' · '+v.name,v.min,v.max,v.step,v.initial,x=>{vals[v.name]=x;update()});ins[v.name]=input;input.addEventListener('pro-sync',()=>input.previousElementSibling.textContent=fmt(vals[v.name]))}button(ctrl,'بازنشانی',()=>{for(const v of c.vars)set(v.name,v.initial);pop.hidden=true});button(ctrl,'ثبت نتیجه',()=>{records.push({parameters:{...vals},result:c.calc(vals)});saved.textContent=records.length+' اجرای ثبت‌شده'});button(ctrl,'دریافت JSON',()=>save(new Blob([JSON.stringify(records,null,2)],{type:'application/json'}),'experiment.json'));update();return a}
function imageStudio(p,mode){const seg=mode==='mask',a=panel(p,seg?'استودیوی قطعه‌بندی پیکسلی':'آزمایشگاه تصویر، کانال و تنسور',seg?'روی خود عکس یا شبکه بزرگ‌نمایی پیکسل‌های واقعی انتخاب کنید. ماسک با ابعاد اصلی تصویر و پوشش رنگی هم‌زمان به‌روز می‌شوند.':'تصویر واقعی را بدون کوچک‌سازی داده پردازش کنید؛ کانال‌ها، ناحیه محلی و توزیع شدت را بررسی کنید.');a.dataset.studio=mode;
const controls=el(a,'div','pro-controls'),grid=el(a,'div','pro-grid'),left=el(grid,'div','pro-pane'),right=el(grid,'div','pro-pane');el(left,'h4','',seg?'تصویر اصلی و پوشش':'تصویر اصلی / کانال انتخابی');let main=can(left,1,1,'تصویر اصلی قابل انتخاب',true);main.style.width='100%';el(right,'h4','',seg?'ماسک دودویی مستقل':'نمای کانال‌های R، G، B و Y');let mask=seg?can(right,1,1,'ماسک دودویی'):null;if(mask)mask.style.width='100%';let channels=[];if(!seg){let ch=el(right,'div','pro-grid');for(const k of ['R','G','B','Y']){let d=el(ch,'div','');el(d,'small','',k);let c=can(d,1,1,'کانال '+k);channels.push(c)}}
const info=el(a,'div','pro-metrics'),g2=el(a,'div','pro-grid'),roi=el(g2,'div','pro-pane'),stats=el(g2,'div','pro-pane');el(roi,'h4','', 'نمای پیکسل واقعی و انتخاب دقیق');let zoom=can(roi,256,256,'شبکه بزرگ‌نمایی پیکسل‌ها',true);zoom.style.width='100%';zoom.style.maxWidth='400px';let coord=el(roi,'p','pro-status');el(stats,'h4','','هیستوگرام شدت کل تصویر');const histogramControls = el(stats, 'div', 'pro-controls');
const histogram = interactivePlot(stats, histogramControls, 'هیستوگرام RGB و شدت', {bars:true, cumulative:true});
const legend = el(stats, 'div', 'pro-controls pro-hist-series');
const channelToggles = CHANNELS.map((name, i) => {
    const label = el(legend, 'label');
    const toggle = el(label, 'input');
    toggle.type = 'checkbox';
    toggle.checked = true;
    toggle.onchange = drawHist;
    const swatch = el(label, 'i');
    swatch.style.backgroundColor = CHART_COLORS[i];
    el(label, 'span', '', name);
    return toggle;
});
const rangeInfo = el(stats, 'div', 'pro-metrics');
const matrixArea=el(a,'div','pro-pane');el(matrixArea,'h4','','ماتریس‌های پیکسلی هم‌تراز در ناحیه انتخابی');const matrixCtrl=el(matrixArea,'div','pro-controls');let matrixGrid=el(matrixArea,'div','pro-grid');let matrixNames=['R','G','B','Y'];if(seg)matrixNames.push('M');let matrixDivs={};for(let k of matrixNames){let d=el(matrixGrid,'div','pro-pane');el(d,'h4','',k==='M'?'M · ماسک ۰/۱':k+' · ماتریس');matrixDivs[k]=el(d,'div','pro-matrix')}
let src=null,processed=null,M=null,W=0,H=0,x=0,y=0,span=8,brush=0,erase=false,alpha=.45,threshold=125,channel='RGB',gain=1,bias=0,normal=false,seq=0,undo=[],modeEdit=seg,statCache=null;
const pixelEdits = new Map();
const pixelUndo = [];
const pixelEditor = seg ? null : createPixelEditor();

function createPixelEditor() {
    const editor = el(roi, 'div', 'pro-rgb-editor');
    editor.dataset.rgbEditor = '';
    el(editor, 'h4', '', 'ویرایش RGB پیکسل انتخابی');
    el(editor, 'p', 'pro-source', 'مقادیر ۰ تا ۲۵۵ پیش از اعمال ضریب روشنایی و افست وارد می‌شوند.');
    const form = el(editor, 'form', 'pro-controls');
    const fields = CHANNELS.slice(0, 3).map(name => {
        const input = el(el(form, 'label', '', name), 'input');
        input.type = 'number';
        input.min = 0;
        input.max = 255;
        input.required = true;
        input.dir = 'ltr';
        return input;
    });
    const picker = el(el(form, 'label', '', 'انتخاب رنگ'), 'input');
    picker.type = 'color';
    picker.addEventListener('input', () => {
        fields.forEach((input, i) => { input.value = parseInt(picker.value.slice(1 + i * 2, 3 + i * 2), 16); });
    });
    for (const input of fields) input.addEventListener('input', () => {
        if (fields.every(field => field.validity.valid)) {
            picker.value = hex(fields.map(field => field.valueAsNumber));
        }
    });
    const apply = el(form, 'button', '', 'اعمال RGB');
    apply.type = 'submit';
    form.addEventListener('submit', event => {
        event.preventDefault();
        if (src) editPixel(y * W + x, fields.map(field => field.valueAsNumber));
    });
    const revert = button(form, 'رنگ اصلی پیکسل', () => editPixel(y * W + x, null));
    const undoButton = button(form, 'واگرد RGB', () => {
        if (!pixelUndo.length) return;
        const {index, previous} = pixelUndo.pop();
        x = index % W;
        y = Math.floor(index / W);
        writePixel(index, previous);
        refreshPixels();
    });
    const status = el(editor, 'output', 'pro-status');
    apply.disabled = revert.disabled = undoButton.disabled = true;
    return {fields, picker, apply, revert, undoButton, status};
}

function hex(rgb) {
    return '#' + rgb.map(value => value.toString(16).padStart(2, '0')).join('');
}

function syncPixelEditor() {
    if (!pixelEditor || !src) return;
    const index = y * W + x;
    const rgb = pixelEdits.get(index) || Array.from(src.data.subarray(4 * index, 4 * index + 3));
    pixelEditor.fields.forEach((input, i) => { input.value = rgb[i]; });
    pixelEditor.picker.value = hex(rgb);
    pixelEditor.apply.disabled = false;
    pixelEditor.revert.disabled = !pixelEdits.has(index);
    pixelEditor.undoButton.disabled = !pixelUndo.length;
    pixelEditor.status.textContent = 'تعداد پیکسل‌های ویرایش‌شده: ' + pixelEdits.size;
}

function editPixel(index, rgb) {
    if (!src || (rgb && !rgb.every(value => Number.isInteger(value) && value >= 0 && value <= 255))) return;
    const previous = pixelEdits.get(index);
    const original = src.data.subarray(4 * index, 4 * index + 3);
    const next = rgb?.every((value, i) => value === original[i]) ? null : rgb;
    if (next ? next.every((value, i) => value === previous?.[i]) : !previous) return;
    pixelUndo.push({index, previous});
    if (pixelUndo.length > 100) pixelUndo.shift();
    writePixel(index, next);
    refreshPixels();
}

function writePixel(index, rgb) {
    if (rgb) pixelEdits.set(index, rgb);
    else pixelEdits.delete(index);
    for (let k = 0; k < 3; k++) {
        const offset = index * 4 + k;
        processed.data[offset] = adjustChannel(rgb ? rgb[k] : src.data[offset]);
    }
}

function refreshPixels() {
    statCache = null;
    draw(true);
}

function adjustChannel(value) {
    return clamp(Math.round(gain * value + bias), 0, 255);
}

const yval=(a,i)=>Math.round(.299*a[i]+.587*a[i+1]+.114*a[i+2]);function plane(k,i){const j=i*4;if(k==='M')return M[i];return k==='Y'?yval(processed.data,j):processed.data[j+({R:0,G:1,B:2}[k]||0)]}
function origin(){let n=Math.min(span,W,H);return [clamp(x-Math.floor(n/2),0,W-n),clamp(y-Math.floor(n/2),0,H-n),n]}
function checkpoint(){if(seg&&M){undo.push(M.slice());if(undo.length>4)undo.shift()}}
function preprocess() {
    if (!src) return;
    const pixels = new Uint8ClampedArray(src.data);
    for (let i = 0; i < pixels.length; i += 4) {
        for (let k = 0; k < 3; k++) pixels[i + k] = adjustChannel(pixels[i + k]);
    }
    processed = new ImageData(pixels, W, H);
    for (const [index, rgb] of pixelEdits) writePixel(index, rgb);
    refreshPixels();
}
function globalStats(){if(statCache)return statCache;let hs=Array.from({length:4},()=>new Uint32Array(256));for(let i=0;i<W*H;i++)for(let j=0;j<4;j++)hs[j][plane(matrixNames[j],i)]++;statCache=hs.map(h=>{let min=h.findIndex(x=>x>0),max=255;while(max>0&&!h[max])max--;let total=0;for(let j=0;j<256;j++)total+=j*h[j];return {h,min,max,mean:total/(W*H)}});return statCache}
function drawHist() {
    if (!processed) return;
    const stats = globalStats();
    histogram.update({
        domain: [0, 255],
        xLabel: 'شدت پیکسل',
        yLabel: 'تعداد پیکسل',
        zero: true,
        series: stats.map((entry, i) => ({
            label: CHANNELS[i],
            color: CHART_COLORS[i],
            points: Array.from(entry.h, (count, value) => [value, count]),
            hidden: !channelToggles[i].checked,
        })),
    });
    metrics(rangeInfo, stats.map((entry, i) => [
        CHANNELS[i] + ' · کمینه / بیشینه / میانگین',
        entry.min + ' / ' + entry.max + ' / ' + fmt(entry.mean),
    ]));
}
function renderChannels(){if(seg)return;for(let j=0;j<4;j++){let c=channels[j];c.width=W;c.height=H;let ctx=c.getContext('2d'),im=ctx.createImageData(W,H);for(let i=0;i<W*H;i++){let v=plane(matrixNames[j],i),k=i*4;im.data[k]=j===3||j===0?v:0;im.data[k+1]=j===3||j===1?v:0;im.data[k+2]=j===3||j===2?v:0;im.data[k+3]=255}ctx.putImageData(im,0,0)}}
function drawMain(){let a=new Uint8ClampedArray(processed.data),count=0;for(let i=0;i<W*H;i++){let k=i*4;if(channel!=='RGB'){let v=plane(channel,i);a[k]=a[k+1]=a[k+2]=v}if(seg&&M[i]){count++;a[k]*=1-alpha;a[k+1]=a[k+1]*(1-alpha)+255*alpha;a[k+2]=a[k+2]*(1-alpha)+95*alpha}}main.getContext('2d').putImageData(new ImageData(a,W,H),0,0);if(seg){let ctx=mask.getContext('2d'),im=ctx.createImageData(W,H);for(let j=0;j<M.length;j++){let k=j*4;im.data[k]=im.data[k+1]=im.data[k+2]=255*M[j];im.data[k+3]=255}ctx.putImageData(im,0,0)}let j=y*W+x;metrics(info,[['مختصات (x,y)',x+', '+y],['ابعاد واقعی',W+' × '+H],['RGB',[plane('R',j),plane('G',j),plane('B',j)].join(' / ')],['شدت Y',plane('Y',j)],['تنسور','3 × '+H+' × '+W],...(seg?[['پیکسل منتخب',count],['پوشش',fmt(100*count/(W*H))+'%']]:[])]);}
function local(){let [ox,oy,n]=origin(),ctx=zoom.getContext('2d'),s=zoom.width/n;ctx.clearRect(0,0,zoom.width,zoom.height);for(let j=0;j<n;j++)for(let i=0;i<n;i++){let k=(oy+j)*W+ox+i,r=plane('R',k),g=plane('G',k),b=plane('B',k);if(channel!=='RGB')r=g=b=plane(channel,k);if(seg&&M[k]){r=Math.round(r*(1-alpha));g=Math.round(g*(1-alpha)+255*alpha);b=Math.round(b*(1-alpha)+95*alpha)}ctx.fillStyle=`rgb(${r},${g},${b})`;ctx.fillRect(i*s,j*s,s,s);ctx.strokeStyle='#ffffff66';ctx.strokeRect(i*s,j*s,s,s)}ctx.strokeStyle='#f8d36c';ctx.lineWidth=3;ctx.strokeRect((x-ox)*s+1,(y-oy)*s+1,s-2,s-2);ctx.lineWidth=1;coord.textContent=`ناحیه ${n}×${n} | x=${ox}..${ox+n-1} ، y=${oy}..${oy+n-1} | هر خانه یک پیکسل واقعی`;
for(let k of matrixNames){let d=matrixDivs[k];d.replaceChildren();let t=el(d,'table'),row=el(t,'tr');el(row,'th','','y\\x');for(let i=0;i<n;i++)el(row,'th','',ox+i);for(let j=0;j<n;j++){row=el(t,'tr');el(row,'th','',oy+j);for(let i=0;i<n;i++){let xx=ox+i,yy=oy+j,v=plane(k,yy*W+xx),cell=el(row,'td',xx===x&&yy===y?'selected':'',normal&&k!=='M'?fmt(v/255):v);cell.tabIndex=0;cell.setAttribute('role','button');cell.style.cursor='pointer';cell.onclick=()=>{checkpoint();choose(xx,yy,true)};cell.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();checkpoint();choose(xx,yy,true)}}}}}}
function draw(full=false){if(!processed)return;drawMain();local();syncPixelEditor();if(full){drawHist();renderChannels()}}
function choose(xx,yy,paint,refresh=true){if(!src)return;x=clamp(xx,0,W-1);y=clamp(yy,0,H-1);if(seg&&paint&&modeEdit){for(let j=-brush;j<=brush;j++)for(let i=-brush;i<=brush;i++)if(i*i+j*j<=brush*brush&&x+i>=0&&x+i<W&&y+j>=0&&y+j<H)M[(y+j)*W+x+i]=erase?0:1}if(refresh)draw()}
pointer(main,(xx,yy,start,end)=>{if(start)checkpoint();choose(xx,yy,true,start||end)},seg);pointer(zoom,(xx,yy,start,end)=>{if(!src)return;if(start)checkpoint();let [ox,oy,n]=origin();choose(ox+Math.floor(xx*n/zoom.width),oy+Math.floor(yy*n/zoom.height),true,true)},false);
function load(url,revoke=false){const token=++seq,im=new Image();im.onload=()=>{try{if(token!==seq)return;if(im.naturalWidth*im.naturalHeight>4000000)throw Error('سقف پردازش ۴ میلیون پیکسل است.');const buffer=document.createElement('canvas');buffer.width=im.naturalWidth;buffer.height=im.naturalHeight;
const ctx=buffer.getContext('2d',{willReadFrequently:true});ctx.drawImage(im,0,0);
const image=ctx.getImageData(0,0,buffer.width,buffer.height);
src=image;W=image.width;H=image.height;main.width=W;main.height=H;if(mask){mask.width=W;mask.height=H}
M=new Uint8Array(W*H);undo=[];pixelEdits.clear();pixelUndo.length=0;x=Math.floor(W/2);y=Math.floor(H/2);preprocess()}catch(e){coord.textContent=e.message}finally{if(revoke)URL.revokeObjectURL(url)}};im.onerror=()=>{if(token===seq)coord.textContent='فایل تصویر قابل خواندن نیست.';if(revoke)URL.revokeObjectURL(url)};im.src=url}
let assets=window.PRO_ASSETS.images;let source=select(controls,'نمونه واقعی',Object.keys(assets).map(k=>[k,k]),k=>load(assets[k]));let file=el(controls,'input');file.type='file';file.accept='image/*';file.setAttribute('aria-label','بارگذاری تصویر محلی');file.onchange=()=>{if(file.files[0])load(URL.createObjectURL(file.files[0]),true)};select(controls,'نمای کانال',[['RGB','RGB'],['R','R'],['G','G'],['B','B'],['Y','Y']],v=>{channel=v;draw()});slider(controls,'ضریب روشنایی α',0,3,.05,1,v=>{gain=v;preprocess()});slider(controls,'افست β',-100,100,5,0,v=>{bias=v;preprocess()});slider(matrixCtrl,'ضلع ماتریس محلی',1,16,1,8,v=>{span=v;if(src)local()});select(matrixCtrl,'دامنه عددی',[['raw','۰ تا ۲۵۵'],['norm','۰ تا ۱']],v=>{normal=v==='norm';if(src)local()});button(matrixCtrl,'CSV کامل کانال‌ها',()=>{if(!src)return;let rows=['x,y,R,G,B,Y'+(seg?',M':'')];for(let yy=0;yy<H;yy++)for(let xx=0;xx<W;xx++){let j=yy*W+xx;rows.push([xx,yy,...matrixNames.map(k=>plane(k,j))].join(','))}save(new Blob([rows.join('\n')],{type:'text/csv'}),'pixels-'+W+'x'+H+'.csv')});button(controls,'PNG نمای فعلی',()=>{if(src)png(main,'view-'+W+'x'+H+'.png')});
if(seg){slider(controls,'شعاع قلم · ۰=تک پیکسل',0,35,1,0,v=>brush=v);slider(controls,'شفافیت ماسک',0,100,5,45,v=>{alpha=v/100;draw()});slider(controls,'آستانه Y',0,255,1,125,v=>threshold=v);button(controls,'قلم انتخاب',()=>{erase=false;modeEdit=true});button(controls,'پاک‌کن',()=>{erase=true;modeEdit=true});button(controls,'فقط بررسی پیکسل',()=>modeEdit=false);button(controls,'ماسک آستانه‌ای',()=>{if(!src)return;checkpoint();for(let j=0;j<M.length;j++)M[j]=+(plane('Y',j)>=threshold);draw()});button(controls,'واگرد',()=>{if(undo.length){M=undo.pop();draw()}});button(controls,'پاک‌کردن ماسک',()=>{if(M){checkpoint();M.fill(0);draw()}});button(controls,'PNG ماسک اصلی',()=>{if(M)png(mask,'mask-'+W+'x'+H+'.png')});el(a,'p','pro-source','ماسک دستی یا آستانه‌ای است، نه خروجی مدل آموزش‌دیده. تصاویر محلی ارسال نمی‌شوند.');}
el(a,'p','pro-source','تصاویر نمونه: scikit-image؛ Coffee — Rachel Michetti (CC0)، Coins — Brooklyn Museum Collection (no known restrictions). اندازه فایل اصلی نمونه حفظ شده است.');source.value=seg?'Coins':'Coffee';load(assets[source.value]);return a}
function digitStudio(p){const a=panel(p,'شبکه عصبی واقعی · استودیوی ارقام','دو مجموعه مستقل: Optdigits اصلی ۳۲×۳۲ و MNIST اصلی ۲۸×۲۸. هیچ نمونه ۸×۸ بزرگ‌شده‌ای جایگزین داده اصلی نمی‌شود.');a.dataset.studio='digits';let models=window.PRO_MODELS;if(!models||!models.optdigits||!models.mnist){el(a,'div','pro-warning','داده و وزن واقعی هنوز در این بسته موجود نیست. این استودیو عمداً هیچ رقم یا نتیجه ساختگی نمایش نمی‌دهد. train_digits.py را روی فایل‌های اصلی اجرا کنید و سپس build_studios.py را دوباره اجرا کنید.');return a}
let ctrl=el(a,'div','pro-controls'),arch=el(a,'div','pro-arch'),g=el(a,'div','pro-grid'),l=el(g,'div','pro-pane'),r=el(g,'div','pro-pane');el(l,'h4','','تصویر واقعی آزمون / ترسیم دستی');let c=can(l,32,32,'بوم رقم قابل ویرایش',true);c.style.width='min(100%, 420px)';el(r,'h4','','احتمال کلاس‌ها');let probs=el(r,'div'),met=el(a,'div','pro-metrics'),layer=el(a,'div','pro-pane');el(layer,'h4','','فعال‌سازی واقعی لایه‌های پنهان و logits');let act=el(layer,'div','pro-grid');let history=el(a,'div','pro-pane');el(history,'h4','','تاریخچه آموزش و ماتریس درهم‌ریختگی آزمون');let hg=el(history,'div','pro-grid'), trainingPane=el(hg,'div','pro-pane'), cm=el(hg,'div','pro-matrix');
let key='optdigits',model=models[key],pixels=null,index=0,brush=1,ink=255,erase=false,dirty=false;
let historyMetric = 'both';
const historyControls = el(trainingPane, 'div', 'pro-controls');
select(historyControls, 'معیار آموزش', [
    ['both','زیان نسبی و دقت'],
    ['loss','زیان آموزش'],
    ['accuracy','دقت اعتبارسنجی'],
], value => { historyMetric = value; drawTrainingHistory(); });
const trainingHistory = interactivePlot(trainingPane, historyControls, 'نمودار آموزش');
el(trainingPane, 'p', 'pro-source', 'طلایی: زیان آموزش · سبز: دقت اعتبارسنجی. در نمای مشترک، زیان بر بیشینهٔ زیان همین اجرا تقسیم می‌شود.');

function drawTrainingHistory() {
    const history = model.history;
    const relative = historyMetric === 'both';
    const maxLoss = Math.max(...history.map(epoch => epoch.loss)) || 1;
    trainingHistory.update({
        domain: [1, Math.max(2, history.length)],
        xLabel: 'دورهٔ آموزش',
        yLabel: historyMetric === 'loss' ? 'زیان' : (relative ? 'مقیاس نسبی ۰ تا ۱' : 'دقت (%)'),
        zero: true,
        series: [
            {label:'زیان آموزش', color:CHART_COLORS[3], hidden:historyMetric === 'accuracy',
                points:history.map((epoch,i) => [i+1, relative ? epoch.loss/maxLoss : epoch.loss])},
            {label:'دقت اعتبارسنجی', color:CHART_COLORS[1], hidden:historyMetric === 'loss',
                points:history.map((epoch,i) => [i+1, relative ? epoch.val_accuracy : 100*epoch.val_accuracy])},
        ],
    });
}
function forward(x){let h=Array.from(x,v=>v/255),acts=[];for(let j=0;j<model.layers.length;j++){let l=model.layers[j];h=l.w.map((w,k)=>w.reduce((s,v,i)=>s+v*h[i],l.b[k]));if(j<model.layers.length-1)h=h.map(v=>Math.max(0,v));acts.push(h)}let mx=Math.max(...h),p=h.map(v=>Math.exp(v-mx)),s=sum(p);return {p:p.map(v=>v/s),acts}}
function bars(p,labels,values){p.replaceChildren();let scale=Math.max(.0001,...values.map(Math.abs));for(let j=0;j<values.length;j++){let b=el(p,'div','pro-bar');el(b,'span','',labels[j]);let v=el(b,'i');v.style.width=100*Math.abs(values[j])/scale+'%';v.style.background=values[j]<0?'#d76d62':'';el(b,'span','',fmt(values[j]))}}
function draw(){let ctx=c.getContext('2d'),im=ctx.createImageData(model.side,model.side);pixels.forEach((v,j)=>{let k=j*4;im.data[k]=im.data[k+1]=im.data[k+2]=v;im.data[k+3]=255});ctx.putImageData(im,0,0);let {p,acts}=forward(pixels),k=p.indexOf(Math.max(...p));bars(probs,Array.from({length:10},(_,j)=>j),p.map(v=>100*v));metrics(met,[['داده',model.name],['برچسب واقعی',dirty?'نمونه ویرایش‌شده':model.samples[index].label],['پیش‌بینی',k],['احتمال برتر',fmt(100*p[k])+'%'],['دقت آزمون اصلی',fmt(100*model.test_accuracy)+'%'],['اندازه آزمون',model.test_count]]);act.replaceChildren();for(let j=0;j<acts.length;j++){let box=el(act,'div','pro-pane');el(box,'h4','',j===acts.length-1?'Logits · 10':'ReLU · '+acts[j].length);let b=el(box,'div');bars(b,acts[j].map((_,k)=>k),acts[j])}}
function summary(){arch.replaceChildren();model.architecture.forEach((n,j)=>{if(j)el(arch,'strong','','→');let s=el(arch,'span');el(s,'b','',n);el(s,'small','',j===0?'Input':j===model.architecture.length-1?'Logits':'Linear + ReLU')});drawTrainingHistory();cm.replaceChildren();let table=el(cm,'table'),tr=el(table,'tr');el(tr,'th','','true/pred');for(let i=0;i<10;i++)el(tr,'th','',i);for(let i=0;i<10;i++){let tr=el(table,'tr');el(tr,'th','',i);for(let j=0;j<10;j++){let td=el(tr,'td','',model.confusion[i][j]);if(i===j)td.style.background='#259c7c33'}}}
function load(){c.width=c.height=model.side;pixels=Uint8Array.from(model.samples[index].pixels);dirty=false;draw()}
function paint(x,y,_,end){for(let j=-brush+1;j<brush;j++)for(let i=-brush+1;i<brush;i++)if(x+i>=0&&y+j>=0&&x+i<model.side&&y+j<model.side&&i*i+j*j<brush*brush)pixels[(y+j)*model.side+x+i]=erase?0:ink;dirty=true;if(end)draw()}
let pick=select(ctrl,'دیتاست',[['optdigits','Optdigits 32×32'],['mnist','MNIST 28×28']],v=>{key=v;model=models[key];index=0;sample.max=model.samples.length-1;sample.value=0;sample.dispatchEvent(new Event('input'));summary()});let sample=slider(ctrl,'نمونه آزمون',0,model.samples.length-1,1,0,v=>{index=v;load()});slider(ctrl,'قلم',1,5,1,1,v=>brush=v);slider(ctrl,'شدت قلم',0,255,1,255,v=>ink=v);button(ctrl,'قلم',()=>erase=false);button(ctrl,'پاک‌کن',()=>erase=true);button(ctrl,'نمونه اصلی',load);button(ctrl,'بوم خالی',()=>{pixels.fill(0);dirty=true;draw()});button(ctrl,'PNG واقعی',()=>png(c,'digit-'+model.side+'.png'));pointer(c,paint);
const attribution = el(a,'p','pro-source','منابع داده: ');
for (const [label, url] of [
  ['E. Alpaydin, C. Kaynak · UCI Optdigits (CC BY 4.0)', 'https://doi.org/10.24432/C50P49'],
  ['Y. LeCun, C. Cortes, C. J. C. Burges · MNIST (CC BY-SA 3.0)', 'https://yann.lecun.com/exdb/mnist/'],
]) {
  const link = el(attribution,'a','',label);
  link.href = url;
  attribution.append(' · ');
}
el(attribution,'span','','۲۰۰ تصویر آزمون از هر مجموعه به‌صورت گزینش‌شده و با مقادیر پیکسلی اصلی نمایش داده می‌شود.');
summary();load();return a}
function init(){for(let [id,c] of Object.entries(C)){const old=document.getElementById(id);if(!old)continue;const host=old.querySelector('.lab-body')||old;let root=el(host,'div','pro-root');host.prepend(root);if(id==='real-digits')digitStudio(root);if(id==='lab-mask'||id==='real-coins')imageStudio(root,'mask');if(id==='real-pixel'||id==='real-light')imageStudio(root,'pixel');equation(root,c,id);if(host!==old){let prior=Array.from(host.children).filter(x=>x!==root),details=el(host,'details','pro-old');el(details,'summary','','مشاهده آزمایشگاه و کنترل‌های نسخه پیشین');for(let node of prior)details.append(node)}}}
window.addEventListener('DOMContentLoaded',init);
})();
