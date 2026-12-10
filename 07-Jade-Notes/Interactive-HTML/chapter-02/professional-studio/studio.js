const ch2 = window.CHAPTER02_DATA;
const partitionNames = ['آموزش', 'اعتبارسنجی', 'آزمون'];
const digitColors = ['#54c5a1', '#e3bf68', '#70a9e3'];
const average = xs => sum(xs) / xs.length;
const mse = (ys, preds) => average(ys.map((y, i) => (y - preds[i]) ** 2));

function tableOf(parent, headers, rows) {
    const table = el(parent, 'table', 'ch2-table');
    const head = el(el(table, 'thead'), 'tr');
    headers.forEach(label => { el(head, 'th', '', label).scope = 'col'; });
    const body = el(table, 'tbody');
    for (const row of rows) {
        const tr = el(body, 'tr');
        row.forEach((value, index) => {
            const cell = el(tr, index ? 'td' : 'th', '', typeof value === 'number' ? fmt(value) : value);
            if (!index) cell.scope = 'row';
        });
    }
    return table;
}

function regressionStudio(host) {
    const studio = panel(host, 'رگرسیون خطی · برازش و ارزیابی مستقل',
        'دادهٔ Diabetes شامل ۴۴۲ مشاهده است. هدف، یک سنجهٔ کمی از پیشرفت بیماری است. تمرین فقط روش ارزیابی را نشان می‌دهد.');
    const r = ch2.regression;
    const controls = el(studio, 'div', 'pro-controls');
    let feature = 2, output = 0, slope = 0, intercept = 0, norm = [], domain = [], best = [];
    let history = [];
    const historyCtrl = el(studio, 'div', 'pro-controls');
    const partition = select(controls, 'نمایش بخش داده', [
        ['0', 'آموزش'], ['1', 'اعتبارسنجی'], ['2', 'آزمون'], ['all', 'هر سه بخش'],
    ], () => draw());
    partition.value = 'all';
    select(controls, 'ویژگی ورودی', r.features.map((name, i) => [String(i), name]), value => {
        feature = Number(value); setFeature();
    }).value = '2';
    select(controls, 'نمودار خروجی', [['0','پیش‌بینی و مشاهده'], ['1','باقیمانده']], value => {
        output = Number(value);
        draw();
    });
    const editable = el(studio, 'div', 'pro-equation');
    editable.innerHTML = '<math dir="ltr" aria-label="معادله پیش‌بینی"><mover><mi>y</mi><mo>^</mo></mover><mo>=</mo><msub><mi>φ</mi><mn>0</mn></msub><mo>+</mo><msub><mi>φ</mi><mn>1</mn></msub><mi>x</mi></math>';
    const parameters = el(studio, 'div', 'pro-controls');
    function numberBox(label, cb) {
        const input = el(el(parameters, 'label', '', label), 'input');
        input.type = 'number'; input.step = 'any'; input.dir = 'ltr';
        input.addEventListener('change', () => {
            if (Number.isFinite(input.valueAsNumber) && Math.abs(input.valueAsNumber) <= 10000) {
                cb(input.valueAsNumber); history = [];
            }
            draw();
        });
        return input;
    }
    const w = numberBox('شیب φ₁', v => slope = v);
    const b = numberBox('عرض از مبدأ φ₀', v => intercept = v);
    const chartControls = el(studio, 'div', 'pro-controls');
    const plot = interactivePlot(studio, chartControls, 'نمودار رگرسیون و باقیمانده', {bars:true});
    const style = chartControls.querySelector('select');
    style.value = 'points'; style.dispatchEvent(new Event('change'));
    const legend = el(studio, 'p', 'pro-status');
    const metricsHost = el(studio, 'div', 'ch2-scroll');
    const historyPlot = interactivePlot(studio, historyCtrl, 'مسیر زیان در گام‌های آموزش');
    const exits = el(studio, 'div', 'pro-controls');
    const indexes = [0,1,2].map(k => r.split.map((s,i) => s === k ? i : -1).filter(i => i >= 0));
    const training = indexes[0];
    const trainingMean = average(training.map(i => r.y[i]));
    const baseline = r.y.map(() => trainingMean);
    const prediction = i => intercept + slope * norm[i];
    const scores = (idx, values) => mse(idx.map(i => r.y[i]), idx.map(i => values[i]));
    function setFeature() {
        const mu = r.multivariate.mean[feature], sd = r.multivariate.scale[feature];
        norm = r.x.map(row => (row[feature] - mu) / sd);
        domain = [Math.min(...norm), Math.max(...norm)];
        const covariance = average(training.map(i => norm[i] * (r.y[i] - trainingMean)));
        const variance = average(training.map(i => norm[i] ** 2));
        best = [trainingMean, covariance / variance];
        [intercept, slope] = [trainingMean, 0];
        history = [];
        draw();
    }
    function addStep() {
        if (!history.length) history.push(scores(training, r.y.map((_, i) => prediction(i))));
        const error = training.map(i => prediction(i) - r.y[i]);
        const g0 = 2 * average(error);
        const g1 = 2 * average(training.map((i,j) => error[j] * norm[i]));
        intercept -= .12 * g0; slope -= .12 * g1;
        history.push(scores(training, r.y.map((_, i) => prediction(i))));
    }
    function draw() {
        b.value = Number(intercept.toFixed(6)); w.value = Number(slope.toFixed(6));
        const current = r.y.map((_, i) => prediction(i));
        const series = indexes.map((idx,k) => ({
            label: partitionNames[k], color: digitColors[k],
            hidden: partition.value !== 'all' && partition.value !== String(k),
            points: idx.map(i => [norm[i], output ? r.y[i] - current[i] : r.y[i]]).sort((a,b) => a[0]-b[0]),
        }));
        const line = Array.from({length:120}, (_, i) => {
            const x = domain[0] + i / 119 * (domain[1] - domain[0]);
            return [x, output ? 0 : intercept + slope * x];
        });
        const ordered = series.filter(s => !s.hidden).concat({label:'مدل',color:'#f7d88a',points:line});
        plot.update({domain, xLabel:r.features[feature]+' · استانداردشده', yLabel:output?'باقیمانده':'هدف / پیش‌بینی', series:ordered});
        legend.textContent = 'سبز: آموزش · طلایی: اعتبارسنجی · آبی: آزمون · طلایی روشن: مدل یا خط صفر';
        metricsHost.replaceChildren();
        tableOf(metricsHost,['بخش','تعداد','MSE مدل جاری','MSE مبنای میانگین آموزش'],
            indexes.map((idx,k) => [partitionNames[k],idx.length,scores(idx,current),scores(idx,baseline)]));
        const errors = history.length ? history : [scores(training,current)];
        historyPlot.update({domain:[0,Math.max(1,errors.length-1)], xLabel:'گام',yLabel:'MSE آموزش',
            series:[{label:'MSE',color:'#54c5a1',points:errors.map((v,i)=>[i,v])}],zero:true});
    }
    button(exits, 'برازش بسته با دادهٔ آموزش', () => { [intercept, slope] = best; history = []; draw(); });
    button(exits, 'یک گام نزول گرادیان', () => { addStep(); draw(); });
    button(exits, '۲۰ گام', () => { for (let i=0;i<20;i++) addStep(); draw(); });
    button(exits, 'بازنشانی مدل', setFeature);
    button(exits, 'دریافت CSV و پیش‌بینی', () => {
        const rows = r.y.map((y,i) => [i, r.split[i], r.x[i][feature], norm[i], y, prediction(i), y-prediction(i)]);
        const csv = ['id,split_0train_1val_2test,x_raw,x_scaled,target,prediction,residual',
            ...rows.map(row => row.join(','))].join('\n');
        save(new Blob([csv],{type:'text/csv'}),'chapter02-regression.csv');
    });
    const multi = el(studio, 'details', 'ch2-disclosure');
    el(multi,'summary','','مقایسه با برازش چندویژگی · ۱۰ ورودی');
    el(multi,'p','','ویژگی‌ها تنها با میانگین و انحراف معیار آموزش مقیاس شده‌اند. ضرایب با کمترین مربعات روی آموزش برازش شده‌اند.');
    tableOf(el(multi,'div','ch2-scroll'),['بخش','تعداد','MSE مدل','MSE مبنا'],
        Object.values(r.multivariate.report).map((item,i)=>[partitionNames[i],item.count,item.model,item.baseline]));
    const source = el(studio,'p','pro-source');
    const link = el(source,'a','','منبع داده: Diabetes در scikit-learn');
    link.href = 'https://scikit-learn.org/stable/datasets/toy_dataset.html#diabetes-dataset';
    setFeature();
}

function classifyPixels(pixels, layers) {
    let a = Array.from(pixels, n => n / 255);
    for (let layer = 0; layer < layers.length; layer++) {
        const {w,b} = layers[layer];
        const next = new Array(b.length);
        for (let j = 0; j < b.length; j++) {
            let value = b[j];
            for (let i = 0; i < a.length; i++) value += w[j][i] * a[i];
            next[j] = layer + 1 < layers.length ? Math.max(0,value) : value;
        }
        a = next;
    }
    return a;
}
const from64 = encoded => Uint8Array.from(atob(encoded), x => x.charCodeAt(0));
const loadedBenchmarks = new Map();
function benchmark(key) {
    if (!loadedBenchmarks.has(key)) {
        const raw = document.getElementById('ch2-data-' + key).textContent.trim().split('|');
        loadedBenchmarks.set(key, {pixels:from64(raw[0]), truth:from64(raw[1]), prediction:from64(raw[2])});
    }
    return loadedBenchmarks.get(key);
}
function drawPixels(canvas, pixels, side) {
    canvas.width = canvas.height = side;
    const context = canvas.getContext('2d');
    const rgba = context.createImageData(side, side);
    pixels.forEach((pixel,i) => {
        rgba.data.set([pixel,pixel,pixel,255], i*4);
    });
    context.putImageData(rgba,0,0);
}

function evaluateWorker() {
    self.onmessage = ({data:{pixels, truth, side, layers}}) => {
        const confusion = Array.from({length:10},()=>Array(10).fill(0));
        let correct = 0;
        const n = side * side;
        for (let i = 0; i < truth.length; i++) {
            const scores = classifyPixels(pixels.subarray(i*n,(i+1)*n), layers);
            const guess = scores.indexOf(Math.max(...scores));
            confusion[truth[i]][guess]++;
            if (guess === truth[i]) correct++;
        }
        self.postMessage({accuracy:correct/truth.length, confusion});
    };
}

function benchmarkStudio(host) {
    const studio = panel(host,'مدل و دادهٔ آزمون واقعی',
        'همهٔ نمونه‌های آزمون مستقل سه بنچمارک به‌صورت محلی همراه فایل‌اند. مدل‌های ارقام از فصل اول بازاستفاده شده‌اند. طبقه‌بند Fashion-MNIST برای این فصل آموزش داده شده است.');
    const controls = el(studio,'div','pro-controls');
    let key = 'fashion', index = 0, draft = null, worker, job = 0, evaluatedKey;
    const pick = select(controls,'مجموعهٔ آزمون',Object.entries(ch2.results).map(([name,item])=>[name,item.name]),value=>{
        key=value; index=0; draft=null; setIndex(); render();
    });
    pick.value=key;
    const indexInput = el(el(controls,'label','','شمارهٔ نمونه'), 'input');
    indexInput.type='number'; indexInput.min=0; indexInput.step=1; indexInput.dir='ltr';
    indexInput.onchange=()=>{
        index = clamp(Math.floor(indexInput.valueAsNumber || 0),0,ch2.results[key].size-1);
        draft=null; setIndex(); render();
    };
    function setIndex() {
        indexInput.max = ch2.results[key].size-1;
        indexInput.value = index;
    }
    const grid = el(studio,'div','pro-grid');
    const left = el(grid,'div','pro-pane'), right = el(grid,'div','pro-pane');
    const canvas = can(left,28,28,'تصویر آزمون و بوم پیکسلی',true);
    canvas.classList.add('ch2-pixel-canvas');
    const xy = el(left,'div','pro-controls');
    let px=0,py=0, intensity=255;
    const xyStatus = el(left,'output','pro-status');
    function coord(){xyStatus.textContent='مختصات پیکسل: '+px+' ، '+py;}
    slider(xy,'شدت قلم',0,255,1,255,value=>intensity=value);
    button(xy,'بازگردانی نمونه',()=>{draft=null;render();});
    button(xy,'PNG در اندازهٔ اصلی',()=>png(canvas,key+'-'+index+'.png'));
    const details = el(right,'div','pro-metrics');
    const probability = el(right,'div','ch2-probability');
    const actions = el(studio,'div','pro-controls');
    const status = el(studio,'output','pro-status');
    status.setAttribute('aria-live','polite');
    const resultTable = el(studio,'div','ch2-scroll');
    const gallery = el(studio,'div','ch2-digit-grid');
    const fashionHistory = el(studio,'details','ch2-disclosure');
    el(fashionHistory,'summary','','تاریخچهٔ آموزش Fashion-MNIST · فقط روی اعتبارسنجی');
    const historyControls=el(fashionHistory,'div','pro-controls');
    const historyPlot=interactivePlot(fashionHistory,historyControls,'روند صحت اعتبارسنجی');
    const history=ch2.results.fashion.history;
    historyPlot.update({domain:[1,history.length],xLabel:'دوره',yLabel:'صحت (%)',
        series:[{label:'اعتبارسنجی',color:'#54c5a1',points:history.map(v=>[v.epoch,100*v.accuracy])}]});
    const refs = el(studio,'p','pro-source');
    for (const [name,url] of [['MNIST · CC BY-SA 3.0','https://yann.lecun.com/exdb/mnist/'],
        ['Optdigits · CC BY 4.0','https://doi.org/10.24432/C50P49'],
        ['Fashion-MNIST · MIT','https://github.com/zalandoresearch/fashion-mnist']]) {
        const a=el(refs,'a','',name);a.href=url;refs.append(' · ');
    }
    const currentPixels = () => {
        const data=benchmark(key), n=ch2.results[key].side**2;
        return data.pixels.subarray(index*n,(index+1)*n);
    };
    function render() {
        const meta=ch2.results[key], data=benchmark(key);
        px=clamp(px,0,meta.side-1);py=clamp(py,0,meta.side-1);coord();
        const values = draft || currentPixels();
        drawPixels(canvas,values,meta.side);
        const scores=classifyPixels(values,ch2.layers[key]), peak=Math.max(...scores), best=scores.indexOf(peak);
        const masses = key === 'fashion'
            ? scores.map(s => 1 / (1 + Math.exp(-s)))
            : scores.map(s=>Math.exp(s-peak));
        const prob = masses.map(p=>100*p/sum(masses));
        metrics(details,[['مجموعه',meta.name],['ابعاد',meta.side+' × '+meta.side],['برچسب نمونهٔ اصلی',meta.classes[data.truth[index]]],
            ['پیش‌بینی بوم فعلی',meta.classes[best]],['وضعیت',draft?'ویرایش شده':'آزمون اصلی']]);
        probability.replaceChildren();
        prob.forEach((p,k)=>{
            const tile=el(probability,'label','',meta.classes[k]+' · '+fmt(p)+'%');
            const bar=el(tile,'progress');bar.max=100;bar.value=p;
        });
        drawResult(meta,meta.confusion,meta.accuracy);
        if (gallery.dataset.key !== key) {
            gallery.replaceChildren();
            gallery.dataset.key=key;
            for (const i of meta.gallery) {
                const tile=button(gallery,meta.classes[data.truth[i]]+' ← '+meta.classes[data.prediction[i]],()=>{
                    index=i;draft=null;setIndex();render();
                });
                const thumb=can(tile,meta.side,meta.side,'نمونهٔ '+i);
                const n=meta.side**2;
                drawPixels(thumb,data.pixels.subarray(i*n,(i+1)*n),meta.side);
            }
        }
    }
    function drawResult(meta, matrix, accuracy) {
        resultTable.replaceChildren();
        const text = el(resultTable,'p','',meta.training+' آموزش · '+meta.validation+' اعتبارسنجی · '+meta.size+' آزمون مستقل · صحت '+fmt(100*accuracy)+'٪');
        text.dataset.ch2Accuracy=String(accuracy);
        tableOf(resultTable,['واقعی ↓ / پیش‌بینی ←',...meta.classes],
            matrix.map((row,i)=>[meta.classes[i],...row]));
    }
    function paint(x,y) {
        if (!draft) draft=Uint8Array.from(currentPixels());
        draft[y*ch2.results[key].side+x]=intensity;px=x;py=y;render();
    }
    pointer(canvas,(x,y,_,end)=>{
        if (!draft) draft=Uint8Array.from(currentPixels());
        draft[y*ch2.results[key].side+x]=intensity;px=x;py=y;
        if(end)render();
    });
    canvas.tabIndex=0;
    canvas.addEventListener('keydown', event => {
        const shift={ArrowLeft:[-1,0],ArrowRight:[1,0],ArrowUp:[0,-1],ArrowDown:[0,1]}[event.key];
        if (shift) {
            event.preventDefault();
            px=clamp(px+shift[0],0,canvas.width-1);py=clamp(py+shift[1],0,canvas.height-1);
            coord();
        } else if (event.key===' ') {event.preventDefault();paint(px,py);}
    });
    const run=button(actions,'اجرای مدل روی کل آزمون',()=>{
        const mine=++job;
        evaluatedKey=key;
        const data=benchmark(evaluatedKey), meta=ch2.results[evaluatedKey];
        const code=classifyPixels.toString()+';('+evaluateWorker.toString()+')();';
        const url=URL.createObjectURL(new Blob([code],{type:'application/javascript'}));
        worker=new Worker(url);
        run.disabled=true;
        status.textContent='در حال محاسبهٔ پیش‌بینی‌های '+meta.name+'…';
        function finish() {
            worker.terminate();URL.revokeObjectURL(url);run.disabled=false;
        }
        worker.onmessage=({data:reply})=>{
            finish();
            if (mine!==job) return;
            if (key===evaluatedKey) drawResult(meta,reply.confusion,reply.accuracy);
            status.textContent=meta.name+' · آزمون کامل انجام شد · صحت '+fmt(reply.accuracy*100)+'٪';
            status.dataset.complete=evaluatedKey;
        };
        worker.onerror=()=>{
            finish();
            status.textContent='آزمون کامل اجرا نشد. نتیجهٔ ثبت‌شده همچنان نمایش داده می‌شود.';
        };
        worker.postMessage({pixels:data.pixels,truth:data.truth,side:meta.side,layers:ch2.layers[evaluatedKey]});
    });
    button(actions,'دریافت CSV برچسب و پیش‌بینی',()=>{
        const d=benchmark(key);
        const rows=Array.from(d.truth,(y,i)=>[i,y,d.prediction[i]].join(','));
        save(new Blob([['index,label,prediction',...rows].join('\n')],{type:'text/csv'}),key+'-test.csv');
    });
    setIndex(); render();
}

function setupChapter02() {
    regressionStudio(document.getElementById('ch2-regression'));
    benchmarkStudio(document.getElementById('ch2-benchmark'));
    digitStudio(document.getElementById('ch2-digits'));
    imageStudio(document.getElementById('ch2-pixels'),'pixel');
    imageStudio(document.getElementById('ch2-mask'),'mask');
    for (const button of document.querySelectorAll('[data-ch2-video]')) {
        button.addEventListener('click',()=>{
            const source = document.getElementById(button.dataset.ch2Video);
            const player = document.createElement('video');
            player.controls = true;
            player.preload = 'metadata';
            const url=URL.createObjectURL(new Blob([from64(source.textContent.trim())],{type:'video/webm'}));
            player.src=url;
            window.addEventListener('pagehide',()=>URL.revokeObjectURL(url),{once:true});
            button.replaceWith(player);
            player.play().catch(()=>{});
        },{once:true});
    }
}
window.addEventListener('DOMContentLoaded',setupChapter02);
