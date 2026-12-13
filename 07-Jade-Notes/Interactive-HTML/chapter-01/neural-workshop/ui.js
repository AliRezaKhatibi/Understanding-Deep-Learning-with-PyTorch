(() => {
    'use strict';
    const {format,sequence,lerp,clamp} = window.NWMath;
    const ns = 'http://www.w3.org/2000/svg';
    const colors = ['var(--nw-a)','var(--nw-b)','var(--nw-spot)','var(--red)'];

    function element(parent, name, text, cls) {
        const node = document.createElement(name);
        if (text !== null && text !== undefined) node.textContent = text;
        if (cls) node.className = cls;
        parent.append(node);
        return node;
    }

    function shape(parent, name, attrs, text) {
        const node = document.createElementNS(ns,name);
        for (const [k,v] of Object.entries(attrs)) node.setAttribute(k,v);
        if (text !== undefined) node.textContent = text;
        parent.append(node);
        return node;
    }

    function button(parent, text, fn) {
        const node = element(parent,'button',text);
        node.type = 'button';
        node.addEventListener('click',fn);
        return node;
    }

    function select(parent, text, options, start, fn) {
        const label = element(parent,'label');
        element(label,'span',text);
        const input = element(label,'select');
        input.setAttribute('aria-label',text);
        for (const [id,labelText] of options) element(input,'option',labelText).value = id;
        input.value = start;
        input.addEventListener('change',() => fn(input.value));
        return input;
    }

    function slider(parent, text, min, max, step, start, fn) {
        const label = element(parent,'label'), readout = element(label,'span',text);
        const input = element(label,'input');
        input.type = 'range';
        input.setAttribute('aria-label',text);
        Object.assign(input,{min,max,step,value:start});
        const output = element(label,'output',start);
        input.addEventListener('input',() => {
            output.value = input.value;
            fn(Number(input.value));
        });
        return input;
    }

    function panel(parent,title,description) {
        const article = element(parent,'article',null,'nw-article');
        element(article,'h3',title);
        element(article,'p',description);
        const controls = element(article,'div',null,'nw-controls');
        const metrics = element(article,'div',null,'nw-metrics');
        const stage = element(article,'div',null,'nw-panel');
        return {article,controls,metrics,stage};
    }

    function metrics(parent, pairs) {
        parent.replaceChildren();
        for (const [key,value] of pairs) {
            const item = element(parent,'div');
            element(item,'small',key);
            element(item,'strong',typeof value === 'number' ? format(value,6) : value);
        }
    }

    function strip(parent, steps) {
        const list = element(parent,'ol',null,'nw-gates');
        for (const [name,note] of steps) {
            const item = element(list,'li');
            element(item,'b',name);
            element(item,'small',note);
        }
        return list;
    }

    function svg(parent,width,height,description) {
        return shape(parent,'svg',{viewBox:`0 0 ${width} ${height}`,role:'img','aria-label':description,
            class:'nw-chart',direction:'ltr'});
    }

    function legend(parent, series) {
        const root = element(parent,'div',null,'nw-chart-legend');
        for (const {name,color} of series) {
            if (name) element(root,'span',name).style.setProperty('--legend-color',color);
        }
    }

    function line(parent, options) {
        const {domain,xLabel,yLabel,curves,marker,field,points = [], guides = []} = options;
        const width = clamp(Math.floor(parent.clientWidth-18) || 450,220,560);
        const height = 235, left = 44, right = width-16, top = 23, bottom = 188;
        const [[xa,xb],[ya,yb]] = domain;
        const x = t => lerp(left,right,(t-xa)/(xb-xa));
        const y = t => lerp(bottom,top,(t-ya)/(yb-ya));
        const root = svg(parent,width,height,yLabel+' نسبت به '+xLabel);
        if (field) {
            const n = 21, cw = (right-left)/n, ch = (bottom-top)/n;
            for (let j=0; j<n; j++) for (let i=0; i<n; i++) {
                const value = field(lerp(xa,xb,(i+.5)/n),lerp(ya,yb,(j+.5)/n));
                shape(root,'rect',{x:left+i*cw,y:bottom-(j+1)*ch,width:cw+.2,height:ch+.2,
                    fill:value?colors[0]:colors[1],'fill-opacity':.16});
            }
        }
        for (const i of sequence(5,j=>j/4)) {
            const yy=y(lerp(ya,yb,i)), xx=x(lerp(xa,xb,i));
            shape(root,'line',{x1:left,x2:right,y1:yy,y2:yy,class:'gridline'});
            shape(root,'line',{x1:xx,x2:xx,y1:top,y2:bottom,class:'gridline'});
            shape(root,'text',{x:left-5,y:yy+4,'text-anchor':'end'},format(lerp(ya,yb,i),2));
            if (width>325 || i%0.5===0) shape(root,'text',{x:xx,y:bottom+17,'text-anchor':'middle'},format(lerp(xa,xb,i),2));
        }
        shape(root,'text',{x:left,y:15},yLabel);
        shape(root,'text',{x:(left+right)/2,y:228,'text-anchor':'middle'},xLabel);
        for (const item of [...curves,...guides]) {
            if (item.data.length === 0) continue;
            shape(root,'polyline',{points:item.data.map(([a,b]) => `${x(a)},${y(b)}`).join(' '),
                fill:'none',stroke:item.color,'stroke-width':item.width||2.5,'stroke-dasharray':item.dash||'none'});
        }
        for (const p of points) shape(root,'circle',{cx:x(p.x),cy:y(p.y),r:5,fill:p.color,stroke:'var(--paper)','stroke-width':1.4});
        if (marker) shape(root,'circle',{cx:x(marker[0]),cy:y(marker[1]),r:5,fill:colors[2],stroke:'var(--paper)','stroke-width':1.4});
        legend(parent,[...curves,...guides]);
        return root;
    }

    function bars(parent, items, min, max, description) {
        const width = clamp(Math.floor(parent.clientWidth-18) || 450,195,560);
        const root = svg(parent,width,32*items.length+8,description);
        const x = value => lerp(Math.min(width*.32,100),width-Math.min(width*.23,65),(value-min)/(max-min||1));
        const anchor = x(clamp(0,min,max));
        items.forEach(([label,value,color], i) => {
            const cy=8+i*32, end=x(value);
            shape(root,'rect',{x:x(min),y:cy,width:x(max)-x(min),height:20,rx:4,fill:'var(--soft)'});
            shape(root,'rect',{x:Math.min(anchor,end),y:cy,width:Math.abs(end-anchor),height:20,rx:4,fill:color||colors[0]});
            shape(root,'text',{x:x(min)-5,y:cy+14,'text-anchor':'end'},label);
            shape(root,'text',{x:width-4,y:cy+14,'text-anchor':'end'},format(value,2));
        });
        return root;
    }

    function heat(parent, rows, title, opts={}) {
        const figure=element(parent,'figure');
        const canvas=element(figure,'canvas');
        [canvas.height, canvas.width] = [rows.length,rows[0].length];
        canvas.setAttribute('aria-label',title);
        const painter=canvas.getContext('2d'), pixels=painter.createImageData(canvas.width,canvas.height);
        let max=1;
        if(opts.signed) max=Math.max(.000001,...rows.map(row=>Math.max(...row.map(Math.abs))));
        for (let y=0;y<canvas.height;y++) for(let x=0;x<canvas.width;x++) {
            const value=rows[y][x], j=(y*canvas.width+x)*4;
            if (opts.signed) {
                const v=clamp(Math.abs(value)/max,0,1), color=value<0?[60,143,239]:[241,133,48];
                color.forEach((c,i) => pixels.data[j+i]=lerp(23,c,v));
            } else {
                const v=clamp(value,0,1)*255;
                pixels.data[j]=pixels.data[j+1]=pixels.data[j+2]=v;
            }
            pixels.data[j+3]=255;
        }
        painter.putImageData(pixels,0,0);
        element(figure,'figcaption',`${title} · ${canvas.width} × ${canvas.height}${opts.signed?' · بیشینهٔ قدرمطلق '+format(max):''}`);
        return canvas;
    }

    async function copy(text) {
        try {
            await navigator.clipboard.writeText(text);
            return true;
        } catch {
            const helper=document.createElement('textarea');
            helper.value=text;
            helper.style.cssText='position:fixed;opacity:0;pointer-events:none';
            document.body.append(helper);
            helper.select();
            const ok=document.execCommand('copy');
            helper.remove();
            return ok;
        }
    }

    function download(text, name, type='text/plain;charset=utf-8') {
        const url=URL.createObjectURL(new Blob([text],{type})), a=document.createElement('a');
        a.href=url;
        a.download=name;
        a.click();
        setTimeout(() => URL.revokeObjectURL(url),1200);
    }

    function pythonTools(parent,id,initial) {
        const box=element(parent,'details',null,'nw-script');
        element(box,'summary','کد پایتون آزمایش');
        const controls=element(box,'div',null,'nw-chip-row');
        const code=element(box,'pre',initial);
        const status=element(box,'output');
        status.setAttribute('aria-live','polite');
        function set(text) {
            code.textContent=text;
            status.textContent='';
        }
        button(controls,'کپی کد',async()=>status.textContent=await copy(code.textContent)?'کد کپی شد.':'کد را از متن انتخاب و کپی کنید.');
        button(controls,'دریافت فایل .py',()=>download(code.textContent,id+'.py'));
        button(controls,'تمرین در نوت‌بوک',() => window.NWNotebook?.load(id,code.textContent));
        return set;
    }

    function responsive(stage,draw) {
        let w=stage.clientWidth;
        new ResizeObserver(() => {
            if (stage.clientWidth===w) return;
            w=stage.clientWidth;
            draw();
        }).observe(stage);
    }

    window.NWUI={element,shape,button,select,slider,panel,metrics,strip,svg,legend,line,bars,heat,pythonTools,copy,download,responsive,colors};
})();
