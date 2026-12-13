/* Topic-specific views and reproducible Python exercises for Chapter 01. */
(() => {
    'use strict';
    const palette = ['#65dcc0', '#f4c572', '#85b8ff', '#efa7cc'];
    const svgNS = 'http://www.w3.org/2000/svg';
    const digits = n => Number(n.toPrecision(4)).toString().replace('-', '−');
    const range = (a, b, count = 81) => Array.from({length: count}, (_, i) => a + (b - a) * i / (count - 1));
    const series = (label, points, kind = 'line', color = palette[0]) => ({label, points, kind, color});
    const curve = (label, a, b, fn, color) => series(label, range(a, b).map(x => [x, fn(x)]), 'line', color);
    const point = (label, x, y, color = palette[1]) => series(label, [[x, y]], 'dots', color);
    const bars = (labels, values, min = 0, max = null, unit = '') => ({labels, values, min, max, unit});
    const plot = (x, y, groups, options = {}) => ({x, y, groups, ...options});
    const normal = (x, mu, sigma = 1) => Math.exp(-.5 * ((x - mu) / sigma) ** 2) / (sigma * Math.sqrt(2 * Math.PI));
    const sig = z => 1 / (1 + Math.exp(-z));
    const imageIDs = ['lab-mask', 'real-coins', 'real-pixel', 'real-light'];

    function node(parent, name, text, cls) {
        const element = document.createElement(name);
        if (text) element.textContent = text;
        if (cls) element.className = cls;
        parent.append(element);
        return element;
    }

    function shape(parent, name, attributes, text) {
        const element = document.createElementNS(svgNS, name);
        for (const [key, value] of Object.entries(attributes)) element.setAttribute(key, value);
        if (text !== undefined) element.textContent = text;
        parent.append(element);
        return element;
    }

    function rootSVG(stage, width, height) {
        return shape(stage, 'svg', {viewBox: `0 0 ${width} ${height}`, 'aria-hidden': 'true', direction: 'ltr'});
    }

    function legend(stage, groups) {
        const list = node(stage, 'ul', null, 'topic-legend');
        for (const group of groups) {
            const item = node(list, 'li');
            node(item, 'i').style.background = group.color;
            node(item, 'span', group.label);
        }
    }

    function chart(stage, spec, width) {
        const svg = rootSVG(stage, width, 230);
        const box = {left: 46, right: width - 18, top: 28, bottom: 181};
        const points = spec.groups.flatMap(group => group.points);
        const bounds = (given, i) => {
            if (given) return given;
            const values = points.map(p => p[i]);
            const lo = Math.min(...values), hi = Math.max(...values);
            const pad = (hi - lo) * .06 || .5;
            return [lo - pad, hi + pad];
        };
        const [xa, xb] = bounds(spec.xlim, 0), [ya, yb] = bounds(spec.ylim, 1);
        const px = v => box.left + (v - xa) / (xb - xa) * (box.right - box.left);
        const py = v => box.bottom - (v - ya) / (yb - ya) * (box.bottom - box.top);
        const text = (x, y, value, anchor = 'middle') => shape(svg, 'text', {x, y, 'text-anchor': anchor, class: 'topic-axis'}, value);
        for (const y of range(ya, yb, 5)) {
            shape(svg, 'line', {x1: box.left, x2: box.right, y1: py(y), y2: py(y), class: 'topic-grid'});
            text(box.left - 6, py(y) + 4, digits(y), 'end');
        }
        const allTicks = spec.xticks || range(xa, xb, 5);
        const ticks = width < 330 && allTicks.length > 4
            ? [allTicks[0], allTicks[Math.floor(allTicks.length / 2)], allTicks.at(-1)]
            : allTicks;
        for (const x of ticks) {
            shape(svg, 'line', {x1: px(x), x2: px(x), y1: box.top, y2: box.bottom, class: 'topic-grid'});
            text(px(x), box.bottom + 18, digits(x));
        }
        text(box.left, 17, spec.y, 'start');
        text((box.left + box.right) / 2, 224, spec.x);
        for (const group of spec.groups) {
            if (group.kind !== 'dots') {
                shape(svg, 'polyline', {
                    points: group.points.map(([x, y]) => px(x) + ',' + py(y)).join(' '),
                    fill: 'none', stroke: group.color, 'stroke-width': group.kind === 'guide' ? 1.4 : 2.6,
                    'stroke-dasharray': group.kind === 'guide' ? '5 4' : 'none',
                });
            }
            if (group.kind === 'dots' || group.kind === 'steps') {
                for (const [x, y] of group.points) {
                    shape(svg, 'circle', {cx: px(x), cy: py(y), r: group.points.length > 20 ? 3 : 5,
                        fill: group.color, stroke: '#102721', 'stroke-width': 1});
                }
            }
        }
        legend(stage, spec.groups.filter(group => group.label));
    }

    function barChart(stage, spec, width) {
        const {labels, values, min, unit} = spec;
        const max = spec.max ?? Math.max(min + 1, ...values);
        const svg = rootSVG(stage, width, labels.length * 38 + 19);
        const left = Math.min(110, width * .32);
        const right = width - Math.min(74, width * .22);
        const px = value => left + (value - min) / (max - min) * (right - left);
        const baseline = px(Math.min(max, Math.max(min, 0)));
        shape(svg, 'line', {class:'topic-grid', x1:baseline, x2:baseline, y1:6, y2:labels.length * 38});
        labels.forEach((label, index) => {
            const y = 10 + index * 38, value = values[index];
            const color = spec.colors?.[index] ?? palette[index % palette.length];
            shape(svg, 'rect', {x: left, y, width: right - left, height: 23, rx: 5, fill: '#adc8be15'});
            shape(svg, 'rect', {x: Math.min(baseline, px(value)), y, width: Math.abs(px(value) - baseline), height: 23, rx: 5, fill: color});
            shape(svg, 'text', {x: left - 6, y: y + 16, 'text-anchor':'end', class:'topic-axis'}, label);
            shape(svg, 'text', {x: width - 5, y: y + 16, 'text-anchor':'end', class:'topic-axis'}, digits(value) + unit);
        });
    }

    function blocks(stage, items) {
        const flow = node(stage, 'ol', null, 'topic-architecture');
        for (const [label, value] of items) {
            const item = node(flow, 'li');
            node(item, 'small', label);
            const result = node(item, 'b', String(value));
            result.dir = 'auto';
        }
    }

    function network(v) {
        const sizes = [v.d, ...Array(v.l).fill(v.w), v.o];
        const params = sizes.slice(1).map((out, i) => out * (sizes[i] + 1));
        return {
            blocks: sizes.map((n, i) => [i === 0 ? 'ورودی' : i === sizes.length - 1 ? 'خروجی' : 'پنهان ' + i,
                i === 0 ? n : n + ' واحد · ' + params[i - 1] + ' پارامتر']),
            bars: bars(['اول', 'میانی', 'خروجی'], [params[0], params.slice(1, -1).reduce((a,b) => a+b, 0), params.at(-1)]),
        };
    }

    function maskGrid(v) {
        const svgText = v.a <= v.h * v.w ? Math.round(100 * v.a / (v.h * v.w)) : null;
        return svgText === null
            ? {message: 'تعداد پیکسل‌های انتخابی از ظرفیت تصویر بیشتر است. مساحت تصویر را افزایش دهید یا انتخاب را کم کنید.'}
            : {blocks: [['اندازهٔ تصویر', v.h + ' × ' + v.w], ['کل پیکسل', v.h * v.w]],
               bars: bars(['انتخاب', 'پس‌زمینه'], [v.a, v.h * v.w - v.a], 0, v.h * v.w)};
    }

    function rgb(v) {
        return {swatch: [v.r, v.g, v.b], bars: {
            ...bars(['R','G','B','Y′'], [v.r, v.g, v.b, .299*v.r+.587*v.g+.114*v.b], 0, 255),
            colors: ['#ff7775', '#55d6a1', '#79b5ff', '#dedacf'],
        }};
    }

    function iris(v) {
        const names = ['طول کاسبرگ','عرض کاسبرگ','طول گلبرگ','عرض گلبرگ'];
        const namesEn = ['Setosa','Versicolor','Virginica'];
        return plot(names[v.a] + ' (cm)', names[v.b] + ' (cm)',
            namesEn.map((name, i) => series(name, window.PRO_ASSETS.iris.slice(50*i, 50*i+50).map(row => [row[v.a], row[v.b]]), 'dots', palette[i])));
    }

    const views = {
        'lab-rule': v => {
            const mid = (v.a + v.b) / 2;
            return plot('مقدار ورودی', 'جایگاه روی محور', [
                series('مرز میانی', [[mid, 0],[mid, 1]], 'guide', palette[3]),
                point('بیشینهٔ A', v.a, .25, palette[0]), point('کمینهٔ B', v.b, .5, palette[2]),
                point('نمونهٔ آزمون', v.x, .75),
            ], {xlim:[-1, 51], xticks:[0,10,20,30,40,50], ylim:[0,1]});
        },
        'lab-reg': v => plot('ورودی x', 'خروجی y', [
            curve('خط پیش‌بینی', 0, 10, x => v.w*x + v.b),
            series('نمونهٔ آموزش', [1,2,3,4].map(x => [x,2*x+1]), 'dots', palette[2]),
            ...[1,2,3,4].map((x,i) => series(i === 0 ? 'باقی‌مانده' : '', [[x,2*x+1],[x,v.w*x+v.b]], 'guide', palette[3])),
            point('پیش‌بینی فعلی',v.x,v.w*v.x+v.b),
        ], {xlim:[0,10]}),
        'lab-cls': v => plot('ورودی x', 'احتمال کلاس ۱', [
            curve('سیگموید', -5, 5, x => sig(v.w*x+v.b)),
            series('آستانه', [[-5,v.t],[5,v.t]], 'guide', palette[3]), point('ورودی فعلی',v.x,sig(v.w*v.x+v.b)),
        ], {xlim:[-5,5], ylim:[0,1]}),
        'lab-cluster': v => ({blocks:[['مرکز A',digits(v.a)],['نمونه',digits(v.x)],['مرکز B',digits(v.b)]],
            bars:bars(['تا A','تا B'],[Math.abs(v.x-v.a),Math.abs(v.x-v.b)],0,10)}),
        'lab-mask': maskGrid,
        'lab-gen': v => plot('مقدار نمونه', 'چگالی', [
            curve('سهم A', -9, 9, x => v.p*normal(x,v.a), palette[2]),
            curve('سهم B', -9, 9, x => (1-v.p)*normal(x,v.b), palette[3]),
            curve('چگالی مخلوط', -9, 9, x => v.p*normal(x,v.a)+(1-v.p)*normal(x,v.b)),
        ], {xlim:[-9,9], ylim:[0,.42]}),
        'lab-inpaint': v => ({blocks: [['بالا',v.a],['پایین',v.b],['چپ',v.c],['راست',v.d]],
            swatch: Array(3).fill(Math.round((v.a+v.b+v.c+v.d)/4)),
            bars:bars(['ترمیم'],[(v.a+v.b+v.c+v.d)/4],0,255)}),
        'lab-latent': v => plot('مؤلفهٔ اول z₁', 'مؤلفهٔ دوم z₂', [
            series('مسیر A تا B', [[0,2],[4,6]]), point('A',0,2,palette[2]), point('B',4,6,palette[3]),
            point('نقطهٔ درون‌یابی',4*v.t,2+4*v.t),
        ], {xlim:[-.5,4.5], ylim:[1.5,6.5], xticks:[0,1,2,3,4]}),
        'lab-rl': v => ({blocks:[['گام ۰','−1'],['گام ۱',digits(-v.g)],['گام ۲',digits(v.g**2*v.r)]],
            bars:bars(['۳ گام','۴ گام'],[-1-v.g+v.g**2*v.r,-1-v.g-v.g**2+v.g**3*v.r],-3,20)}),
        'lab-shift': v => plot('مقدار ویژگی', 'چگالی', [
            curve('محیط آموزش', -14, 14, x => normal(x,0)),
            curve('محیط جدید', -14, 14, x => normal(x,v.m,v.s),palette[3]),
        ], {xlim:[-14,14], ylim:[0,1.65], xticks:[-10,-5,0,5,10]}),
        'lab-neuron': v => {
            const z = v.w*v.x+v.b;
            return {blocks:[['ورودی',digits(v.x)],['پیش‌فعال‌سازی',digits(z)]],
                plot:plot('پیش‌فعال‌سازی z', 'خروجی', [
                    curve('ReLU',-15,15,x=>Math.max(0,x)), curve('Sigmoid',-15,15,sig,palette[2]),
                    point('ReLU فعلی',z,Math.max(0,z)),point('Sigmoid فعلی',z,sig(z),palette[3]),
                ], {xlim:[-15,15],ylim:[0,15],xticks:[-15,-10,-5,0,5,10,15]})};
        },
        'lab-gd': v => {
            let weight = v.w;
            const path = [[0,(weight-2)**2]];
            for (let k=1; k<=v.k; k++) {
                weight -= 2*v.e*(weight-2);
                path.push([k,(weight-2)**2]);
            }
            const compress = path.some(([, y]) => y > 1000);
            return plot('شمارهٔ گام', compress ? 'log₁₀(1 + L)' : 'زیان L', [
                series('مسیر به‌روزرسانی', path.map(([k,y])=>[k,compress?Math.log10(1+y):y]), 'steps'),
            ], {xlim:[0,Math.max(1,v.k)],xticks:[...new Set(range(0,v.k,5).map(Math.round))]});
        },
        'lab-split': v => {
            const train=Math.floor(v.n*v.t/100),val=Math.floor(v.n*v.v/100);
            return bars(['آموزش','اعتبارسنجی','آزمون'],[train,val,v.n-train-val],0,v.n);
        },
        'lab-overfit': v => bars(['ضرایب','نمونه‌ها'],[v.d+1,v.n]),
        'lab-token': (v,result) => bars(['توکن ۰','توکن ۱','توکن ۲'],result.slice(0,3).map(([,p])=>100*p),0,100,'%'),
        'lab-network': network,
        'lab-depth': v => plot('عمق z (m)','ارتفاع (px)',[
            curve('اندازهٔ تصویر',1,20,z=>v.f*v.h/z),
            point('فاصلهٔ فعلی',v.z,v.f*v.h/v.z),
        ],{xlim:[1,20],xticks:[1,5,10,15,20]}),
        'real-iris': iris,
        'real-digits': (v,result) => bars(['کلاس ۱','کلاس ۲','کلاس ۳'],result.map(([,p])=>100*p),0,100,'%'),
        'real-pixel': rgb,
        'real-coins': (v,result) => Number.isFinite(result[0][1])
            ? {blocks:[['فقط A',v.a-v.s],['اشتراک',v.s],['فقط B',v.b-v.s]],
               bars:bars(['IoU','Dice'],result.map(([,n])=>n),0,1)}
            : {message: 'اشتراک نامعتبر است یا هر دو ماسک خالی‌اند. تعداد پیکسل‌ها را بررسی کنید.'},
        'real-restore': v => ({blocks:[['خطای مطلق',Math.abs(v.a-v.b)],['خطای مربع',(v.a-v.b)**2]],
            bars:bars(['مرجع','بازسازی'],[v.a,v.b],0,255)}),
        'real-light': v => plot('شدت ورودی','شدت خروجی',[
            curve('قبل از clip',0,255,x=>v.a*x+v.b,palette[2]),
            curve('بعد از clip',0,255,x=>Math.min(255,Math.max(0,v.a*x+v.b))),
            point('شدت فعلی',v.i,Math.min(255,Math.max(0,v.a*v.i+v.b))),
        ],{xlim:[0,255],xticks:[0,64,128,192,255]}),
    };

    function draw(stage, spec, width) {
        stage.replaceChildren();
        if (spec.message) {
            node(stage, 'p', spec.message);
            return;
        }
        if (spec.blocks) blocks(stage, spec.blocks);
        if (spec.swatch) {
            const swatch = node(stage, 'div', 'RGB(' + spec.swatch.join(', ') + ')');
            swatch.dir = 'ltr';
            swatch.style.cssText = 'background:rgb(' + spec.swatch.join(',') + ');padding:.6rem;text-align:center;border-radius:6px;color:' +
                (.299*spec.swatch[0]+.587*spec.swatch[1]+.114*spec.swatch[2] > 145 ? '#12221c' : '#fff');
        }
        if (spec.groups || spec.plot) chart(stage, spec.plot || spec, width);
        if (spec.values || spec.bars) barChart(stage, spec.bars || spec, width);
    }

    async function copy(code, label) {
        try {
            await navigator.clipboard.writeText(code.textContent);
        } catch {
            const selection = window.getSelection(), range = document.createRange();
            range.selectNodeContents(code);
            selection.removeAllRanges();
            selection.addRange(range);
            if (!document.execCommand('copy')) {
                label.textContent = 'کد انتخاب شد. برای کپی از Ctrl+C یا فرمان کپی استفاده کنید.';
                return;
            }
            selection.removeAllRanges();
        }
        label.textContent = 'کد کپی شد.';
    }

    function pythonEditor(parent, id, lesson) {
        const details = node(parent, 'details', null, 'lab-python');
        node(details, 'summary', 'کد پایتون این آزمایش');
        node(details, 'p', 'کد با تنظیمات فعلی ساخته می‌شود. در Python 3.10 به بالا یا Colab اجرا کنید و بعد تغییر پیشنهادی را امتحان کنید.');
        node(details, 'p', lesson.try);
        const button = node(details, 'button', 'کپی کد');
        const download = node(details, 'button', 'دریافت فایل .py');
        const code = node(node(details, 'pre'), 'code');
        const label = node(details, 'output');
        label.setAttribute('aria-live', 'polite');
        button.type = download.type = 'button';
        button.addEventListener('click', () => copy(code, label));
        download.addEventListener('click', () => {
            const url = URL.createObjectURL(new Blob([code.textContent], {type:'text/x-python;charset=utf-8'}));
            const link = document.createElement('a');
            link.href = url;
            link.download = id + '.py';
            link.click();
            setTimeout(() => URL.revokeObjectURL(url), 1000);
        });
        return values => {
            const args = Object.entries(values).map(([name,value]) => name + ' = ' + value).join('\n');
            const prelude = id === 'real-iris' ? 'rows = ' + JSON.stringify(window.PRO_ASSETS.iris) + '\n' : '';
            code.textContent = args + '\n\n' + prelude + lesson.python.trim() + '\n';
            label.textContent = '';
        };
    }

    function mount(parent, id) {
        const lesson = window.CHAPTER01_TEACHING.labs[id];
        const figure = node(parent, 'figure', null, 'topic-visual');
        figure.dataset.topic = id;
        const heading = node(figure, 'div', null, 'topic-heading');
        node(heading, 'h4', lesson.title);
        node(heading, 'small', id === 'real-iris' ? 'دادهٔ واقعی · ۱۵۰ مشاهده' : 'محاسبه با مقادیر فعلی');
        const stage = node(figure, 'div', null, 'topic-stage');
        stage.setAttribute('aria-label', lesson.title);
        const caption = node(figure, 'figcaption', lesson.read);
        if (imageIDs.includes(id)) {
            node(caption, 'small', ' برای آزمایش روی تصویر، از استودیوی پیکسلی همین بخش استفاده کنید.');
        }
        const updateCode = pythonEditor(parent, id, lesson);
        let spec, lastWidth = 0;
        function redraw(force = false) {
            const width = Math.min(460, Math.max(168, Math.floor(stage.clientWidth - 14)));
            if (!spec || (!force && width === lastWidth)) return;
            lastWidth = width;
            draw(stage, spec, width);
        }
        new ResizeObserver(() => redraw()).observe(stage);
        return (values, result) => {
            spec = views[id](values, result);
            redraw(true);
            updateCode(values);
        };
    }

    window.CHAPTER01_TEACHING.mount = mount;
})();
