(() => {
    'use strict';
    const U=window.NWUI;
    let editors;
    let scratch;

    function transfer(id,code) {
        if(!scratch) return;
        scratch.area.value=code;
        scratch.summary.textContent='پیش‌نویس از آزمایش '+id;
        scratch.output.textContent='';
        scratch.box.open=true;
        scratch.area.focus();
        scratch.box.scrollIntoView({block:'start'});
    }

    function mount(workshop) {
        const root=workshop.querySelector('#nw-notebook');
        const book=window.NW_DATA.notebook;
        const buttons=U.element(root,'div',null,'nw-chip-row');
        const readout=U.element(root,'p','سلول‌ها با کتابخانهٔ استاندارد پایتون اجرا می‌شوند. «اجرای همه» هر سلول را با متغیرهای مستقل اجرا می‌کند.','nw-caption');
        readout.setAttribute('aria-live','polite');
        let task=null;
        const allButtons=[];
        const runButton=(container,label,fn) => {
            const b=U.button(container,label,fn);
            allButtons.push(b);
            return b;
        };
        runButton(buttons,'اجرای همهٔ سلول‌های آموزشی',()=>run(editors));
        const stop=U.button(buttons,'توقف اجرا',()=>task?.cancel());
        stop.disabled=true;
        U.button(buttons,'دریافت نوت‌بوک با تغییرات فعلی',()=>{
            const out=structuredClone(book);
            out.cells=out.cells.map(cell=>{
                const current=editors.find(e=>e.id===cell.id);
                return current?{...cell,source:current.area.value.split('\n').map((line,i,lines)=>line+(i<lines.length-1?'\n':''))}:cell;
            });
            if(scratch.area.value.trim()) out.cells.push({cell_type:'code',id:'student-draft',
                metadata:{},execution_count:null,outputs:[],source:scratch.area.value});
            U.download(JSON.stringify(out,null,1)+'\n','chapter01_neural_workshop.ipynb','application/x-ipynb+json');
        });

        function editor(id,title,description,code,open=false) {
            const box=U.element(root,'details');
            box.open=open;
            const summary=U.element(box,'summary',title);
            if(description) U.element(box,'p',description,'nw-caption');
            const area=U.element(box,'textarea');
            area.value=code;
            area.spellcheck=false;
            area.setAttribute('aria-label','ویرایش کد '+title);
            const actions=U.element(box,'div',null,'nw-chip-row');
            const output=U.element(box,'pre','آمادهٔ اجرا');
            output.setAttribute('aria-live','polite');
            output.setAttribute('aria-label','خروجی '+title);
            const cell={id,summary,area,output,box};
            runButton(actions,'اجرای سلول',()=>run([cell]));
            U.button(actions,'کپی سلول',async()=>{
                readout.textContent=await U.copy(area.value)?'کد سلول کپی شد.':'متن سلول را انتخاب و کپی کنید.';
            });
            U.button(actions,'بازیابی نسخهٔ اولیه',()=>{area.value=code;output.textContent='آمادهٔ اجرا';});
            return cell;
        }

        editors=book.cells.flatMap((cell,index)=>{
            if(cell.cell_type!=='code') return [];
            const note=book.cells[index-1].source.slice(1).join('').trim();
            return [editor(cell.id,cell.metadata.title,note,cell.source.join(''),index===2)];
        });
        scratch=editor('scratch','پیش‌نویس آزمایشگاه','پارامترهای جاری یا کد دلخواه را اینجا اجرا کنید.','',false);
        const encode=text=>JSON.stringify(text).replace(/\u2028/g,'\\u2028').replace(/\u2029/g,'\\u2029');

        async function run(cells) {
            if(task || !window.Chapter01Python) return;
            readout.textContent='پایتون آفلاین در حال اجراست…';
            allButtons.forEach(b=>b.disabled=true);
            stop.disabled=false;
            const sources=JSON.stringify(cells.map(cell=>cell.area.value));
            const bridge=`import contextlib, io, json, traceback
sources = json.loads(${encode(sources)})
reports = []
for number, source in enumerate(sources, 1):
    stream = io.StringIO()
    status = True
    with contextlib.redirect_stdout(stream), contextlib.redirect_stderr(stream):
        try:
            exec(compile(source, f"<cell {number}>", "exec"), {"__name__":"__main__"})
        except BaseException:
            status = False
            traceback.print_exc()
    reports.append({"ok":status, "output":stream.getvalue()[:16000]})
print(json.dumps(reports, ensure_ascii=True))`;
            task=window.Chapter01Python.run(bridge);
            try {
                const response=await task.promise;
                let parsed;
                try { parsed=JSON.parse(response); } catch { parsed=null; }
                if(!Array.isArray(parsed)||parsed.length!==cells.length) {
                    readout.textContent=response;
                    return;
                }
                parsed.forEach(({output},i)=>{cells[i].output.textContent=output.trimEnd()||'(no output)';});
                readout.textContent=parsed.filter(item=>item.ok).length+' از '+parsed.length+' سلول اجرا شد.';
            } finally {
                allButtons.forEach(b=>b.disabled=false);
                stop.disabled=true;
                task=null;
            }
        }
    }

    window.NWNotebook={mount,load:transfer};
})();
