const PY_CODE=`# Chapter 1 | Linear regression from examples
# Pure Python; runnable in the browser or locally
x = [1, 2, 3, 4]
y = [55, 65, 75, 85]
mx = sum(x) / len(x)
my = sum(y) / len(y)
w = sum((a-mx)*(b-my) for a,b in zip(x,y)) / sum((a-mx)**2 for a in x)
b = my - w*mx
pred = [w*a+b for a in x]
mae = sum(abs(a-b_) for a,b_ in zip(pred,y)) / len(y)
print(f'w = {w:.2f}, b = {b:.2f}')
print(f'MAE = {mae:.2f}')
print(f'Prediction at 2.5 hours: {w*2.5+b:.2f}')`;
const PY_TORCH=`# Run locally / Colab with PyTorch installed
import torch
from torch import nn

torch.manual_seed(42)
x = torch.tensor([[1.], [2.], [3.], [4.]])
y = torch.tensor([[55.], [65.], [75.], [85.]])
# Standardizing input makes optimization easier
mu, std = x.mean(), x.std(unbiased=False)
xn = (x - mu) / std
model = nn.Linear(1, 1)
optimizer = torch.optim.SGD(model.parameters(), lr=0.1)
for epoch in range(150):
    loss = ((model(xn) - y)**2).mean()
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()
with torch.no_grad():
    print('MSE:', ((model(xn)-y)**2).mean().item())
    print('Prediction:', model((torch.tensor([[2.5]])-mu)/std).item())`;
const questions=[
['کدام مسئله به‌طور معمول با یادگیری ماشین حل می‌شود؟',['تبدیل سلسیوس به فارنهایت','تشخیص تصویر در نورهای متفاوت','محاسبه مساحت مربع'],1,'برای تبدیل واحد و مساحت قاعده دقیق داریم؛ تشخیص تصویر الگوی پیچیده دارد.'],
['در رابطه ŷ=wx+b، کدام موارد پارامترند؟',['x و y','w و b','فقط x'],1,'وزن و بایاس در آموزش تنظیم می‌شوند؛ x ورودی است.'],
['پیش‌بینی قیمت خانه از ویژگی‌های آن چه نوع مسئله‌ای است؟',['رگرسیون','خوشه‌بندی','یادگیری تقویتی'],0,'هدف عددی است.'],
['در یادگیری خودنظارتی، هدف آموزشی از کجا می‌آید؟',['از خود داده','از آزمون نهایی','همیشه از برچسب انسانی'],0,'مانند پیش‌بینی توکن بعدی از متن موجود.'],
['اگر مدل همه نمونه‌های آموزش را درست پیش‌بینی کند، نتیجه چیست؟',['حتماً تعمیم عالی دارد','هنوز باید روی داده مستقل سنجید','دیگر نیازی به ارزیابی نیست'],1,'عملکرد آموزش معیار کافی برای داده جدید نیست.'],
['خروجی نقشه عمق چه نوع وظیفه‌ای است؟',['تنها یک برچسب','پیش‌بینی ساختاریافته','فقط خوشه‌بندی'],1,'برای هر پیکسل یا موقعیت یک مقدار مرتبط تولید می‌شود.'],
['احتمال مدل برای کلاس مثبت ۰٫۷ است؛ با آستانه ۰٫۸ چه تصمیمی می‌گیریم؟',['مثبت','منفی','احتمال به ۰٫۸ تغییر می‌کند'],1,'آستانه تصمیم را عوض می‌کند، نه احتمال تولیدشده.'],
['مدل مولد چه چیزی را هدف قرار می‌دهد؟',['نمونه‌گیری یا تولید داده از الگوی آموخته‌شده','همیشه کپی دقیق داده','فقط پیش‌بینی یک عدد'],0,'نمونه‌ها ممکن است تازه باشند؛ حفظ کردن داده نیز ممکن است.'],
['در یادگیری تقویتی عامل برای چه چیزی آموزش می‌بیند؟',['فقط پاداش لحظه اول','بازده مورد انتظار','فقط شباهت تصویر'],1,'کنش‌ها بر پیامدهای آینده اثر دارند.'],
['کدام عمل نشت اطلاعات ایجاد می‌کند؟',['آموزش روی train','انتخاب پارامتر با validation','تنظیم مکرر مدل با test نهایی'],2,'آزمون نهایی از فرایند تصمیم‌گیری توسعه جدا می‌ماند.'],
['اگر محیط استقرار از محیط آموزش متفاوت باشد، بهترین اقدام چیست؟',['نتیجه آموزش را عیناً گزارش کنیم','روی داده نماینده محیط تازه ارزیابی کنیم','همیشه مدل را بزرگ‌تر کنیم'],1,'تغییر توزیع به ارزیابی مستقل نیاز دارد.'],
['درون‌یابی میان A=(0,2) و B=(4,6) با t=0.25 چیست؟',['(1,3)','(2,4)','(3,5)'],0,'(1−t)A+tB=(1,3).']];
function setupUI(){let sections=$$('.chapter[data-unit]'),nav=$('#toc'),checks=store.get('done',{}),notes=store.get('notes',{});nav.innerHTML=sections.map((s,i)=>`<a class="navlink" href="#${s.id}"><span>${String(i+1).padStart(2,'0')}</span>${$('h2',s).textContent.replace(/^\s*\d+\s*/,'').trim()}</a>`).join('');function progress(){let n=sections.filter(s=>checks[s.id]).length,p=Math.round(100*n/sections.length);$('#progressbar').style.width=p+'%';$('#progresstext').textContent=`${n} از ${sections.length} بخش · ${p}٪`;$$('.navlink').forEach(a=>a.classList.toggle('done',!!checks[a.hash.slice(1)]))}sections.forEach(s=>{let div=document.createElement('div');div.className='checkline';let cb=document.createElement('input');cb.type='checkbox';cb.id='done-'+s.id;cb.checked=!!checks[s.id];let l=document.createElement('label');l.htmlFor=cb.id;l.textContent='این بخش را مطالعه و آزمایش کردم';div.append(cb,l);s.append(div);cb.onchange=()=>{checks[s.id]=cb.checked;store.set('done',checks);progress()}});progress();let dark=store.get('dark',false);document.body.classList.toggle('dark',dark);$('#theme').textContent=dark?'حالت روشن':'حالت تاریک';$('#theme').onclick=()=>{dark=!dark;document.body.classList.toggle('dark',dark);store.set('dark',dark);$('#theme').textContent=dark?'حالت روشن':'حالت تاریک'};$('#present').onclick=()=>{let on=document.body.classList.toggle('present');$('#present').textContent=on?'خروج از ارائه':'حالت ارائه'};$('#print').onclick=()=>window.print();$('#mobilemenu').onclick=()=>{let on=$('.sidebar').classList.toggle('open');$('#mobilemenu').setAttribute('aria-expanded',on)};nav.onclick=e=>{if(e.target.closest('a')){$('.sidebar').classList.remove('open');$('#mobilemenu').setAttribute('aria-expanded','false')}};let obs=new IntersectionObserver(entries=>{for(let e of entries)if(e.isIntersecting)$$('.navlink').forEach(a=>a.classList.toggle('active',a.hash==='#'+e.target.id))},{rootMargin:'-10% 0px -70% 0px'});sections.forEach(s=>obs.observe(s));$('#search').oninput=e=>{let v=e.target.value.trim().toLowerCase(),n=0;sections.forEach(s=>{let match=!v||s.textContent.toLowerCase().includes(v);s.classList.toggle('searchhit',!!v&&match);let link=$(`.navlink[href="#${s.id}"]`);link.style.display=match?'flex':'none';if(match)n++});$('#searchstatus').textContent=v?`${n} بخش منطبق؛ روی فهرست کلیک کن.`:''};$('#notepad').value=store.get('notepad','');$('#notepad').oninput=e=>store.set('notepad',e.target.value);$('#exportnotes').onclick=()=>{let text=$('#notepad').value+'\n\n'+$$('.exercise-note').map((x,i)=>`${i+1}. ${x.value}`).join('\n');downloadText('UDL-Ch01-notes.txt',text)};$$('.exercise-note').forEach((a,i)=>{a.value=notes[i]||'';a.oninput=()=>{notes[i]=a.value;store.set('notes',notes)}});$('#clearprogress').onclick=()=>{if(confirm('فقط وضعیت مطالعه و آزمون پاک شود؟ یادداشت‌ها باقی می‌مانند.')){store.set('done',{});store.set('quiz',{});location.reload()}};let saved=store.get('quiz',{});$('#quiz').innerHTML=questions.map((q,i)=>`<div class="question" data-q="${i}"><fieldset><legend><strong>${i+1}. ${q[0]}</strong></legend>${q[1].map((t,j)=>`<label><input type="radio" name="q${i}" value="${j}" ${saved[i]===j?'checked':''}>${t}</label>`).join('')}</fieldset><div class="answer" aria-live="polite"></div></div>`).join('');function grade(){let right=0,answered=0;questions.forEach((q,i)=>{let a=$(`.question[data-q="${i}"] .answer`),v=saved[i];if(v===undefined){a.textContent='';return}answered++;let ok=v===q[2];if(ok)right++;a.className='answer '+(ok?'correct':'wrong');a.textContent=(ok?'درست. ':'نیاز به بازبینی. ')+q[3]});$('#quizscore').textContent=`${right} پاسخ درست از ${questions.length} · ${answered} پاسخ ثبت شده`};$('#quiz').onchange=e=>{if(e.target.type==='radio'){saved[+e.target.name.slice(1)]=+e.target.value;store.set('quiz',saved);grade()}};$('#quizreset').onclick=()=>{saved={};store.set('quiz',saved);$$('#quiz input').forEach(x=>x.checked=false);grade()};grade();let cards=$$('#glossary-table tbody tr').map(r=>$$('td',r).map(x=>x.textContent.trim())).filter(x=>x.length===3&&x[0]);let i=0,flip=false;function flash(){if(!cards.length)return;$('#flashtext').textContent=flip?`${cards[i][1]} — ${cards[i][2]}`:cards[i][0];$('#flashnum').textContent=`${i+1} / ${cards.length}`;$('#flip').textContent=flip?'نمایش اصطلاح':'نمایش پاسخ'};$('#flip').onclick=()=>{flip=!flip;flash()};$('#nextcard').onclick=()=>{i=(i+1)%cards.length;flip=false;flash()};$('#prevcard').onclick=()=>{i=(i-1+cards.length)%cards.length;flip=false;flash()};flash();$('#glossarysearch').oninput=e=>{$$('#glossary-table tbody tr').forEach(r=>r.hidden=!r.textContent.toLowerCase().includes(e.target.value.trim().toLowerCase()))};let editor=$('#pyeditor');editor.value=PY_CODE;$('#resetcode').onclick=()=>editor.value=PY_CODE;$('#downloadcode').onclick=()=>downloadText('chapter01_example.py',editor.value);$('#downloadtorch').onclick=()=>downloadText('chapter01_pytorch.py',PY_TORCH);$('#torchcode').textContent=PY_TORCH;$('#copycode').onclick=async()=>{try{await navigator.clipboard.writeText(editor.value);$('#pyout').textContent='Copied.'}catch{editor.select();$('#pyout').textContent='Select and copy the code manually.'}};$('#runpy').onclick=runPython;}
function downloadText(name,text){let u=URL.createObjectURL(new Blob([text],{type:'text/plain;charset=utf-8'})),a=document.createElement('a');a.href=u;a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(u),500)}
let pyWorker=null;function runPython(){let out=$('#pyout'),btn=$('#runpy');if(pyWorker){pyWorker.terminate();pyWorker=null}btn.disabled=true;out.textContent='Loading Python runtime (internet required for first load)...';let src=`onmessage=async(e)=>{try{importScripts('https://cdn.jsdelivr.net/pyodide/v0.27.7/full/pyodide.js');let logs=[];let py=await loadPyodide({indexURL:'https://cdn.jsdelivr.net/pyodide/v0.27.7/full/',stdout:x=>logs.push(x),stderr:x=>logs.push(x)});await py.runPythonAsync(e.data);postMessage({ok:true,text:logs.join('\\n')||'(no output)'})}catch(err){postMessage({ok:false,text:String(err)})}}`;let url=URL.createObjectURL(new Blob([src],{type:'text/javascript'}));try{pyWorker=new Worker(url);let finish=(text)=>{out.textContent=text;btn.disabled=false;pyWorker?.terminate();pyWorker=null;URL.revokeObjectURL(url)};let timeout=setTimeout(()=>finish('Execution timed out. Use the downloaded Python file locally.'),45000);pyWorker.onmessage=e=>{clearTimeout(timeout);finish(e.data.text)};pyWorker.onerror=e=>{clearTimeout(timeout);finish('Python runtime unavailable. Download the file and run locally.')};pyWorker.postMessage($('#pyeditor').value)}catch(e){URL.revokeObjectURL(url);btn.disabled=false;out.textContent='Python runtime unavailable: '+e.message}}
window.addEventListener('DOMContentLoaded',()=>{setupLabs();setupUI()});
