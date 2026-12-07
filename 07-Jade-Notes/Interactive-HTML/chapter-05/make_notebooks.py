from pathlib import Path
import nbformat as n
P=Path(__file__).parent
blocks=[
('درستنمایی و پایداری عددی','احتمال‌ها را در لگاریتم جمع کنید. آزمون logits شدید باید مقدار متناهی تولید کند.', '''import math, torch, numpy as np
import torch.nn.functional as F
torch.manual_seed(42)
torch.set_num_threads(1)
z=torch.tensor([-1000.,0.,1000.],dtype=torch.float64)
y=torch.tensor([1.,1.,0.],dtype=torch.float64)
manual=z.clamp_min(0)-z*y+torch.log1p(torch.exp(-z.abs()))
assert torch.allclose(manual,F.binary_cross_entropy_with_logits(z,y,reduction='none'))
print(manual)''','''# TODO: compute stable BCE manually and compare against F.binary_cross_entropy_with_logits
import torch
import torch.nn.functional as F
z=torch.tensor([-1000.,0.,1000.],dtype=torch.float64)
y=torch.tensor([1.,1.,0.],dtype=torch.float64)'''),
('رگرسیون گاوسی','از MSE و Gaussian NLL یکسان با واریانس ثابت استفاده کنید؛ ثابت نرمال‌سازی را حذف نکنید.', '''y=torch.tensor([1.,-2.,3.],dtype=torch.float64)
mu=torch.tensor([0.,0.,0.],dtype=torch.float64,requires_grad=True)
v=torch.ones_like(mu)*2
nll=F.gaussian_nll_loss(mu,y,v,full=True)
mse=F.mse_loss(mu,y)
assert torch.allclose(nll,mse/4+.5*torch.log(torch.tensor(4*math.pi,dtype=torch.float64)))
nll.backward(); print(nll.item(),mu.grad)''','''# TODO: compare Gaussian NLL and MSE using fixed variance 2'''),
('نویز ناهمسان','بهینه بودن واریانس برای خطای ثابت را آزمایش کنید.', '''s=torch.tensor(math.log(4.),dtype=torch.float64,requires_grad=True)
loss=.5*(4*torch.exp(-s)+s); loss.backward()
assert abs(s.grad.item())<1e-12
print(loss.item())''','''# TODO: derive gradient with respect to log variance for residual=2'''),
('مقاومت در برابر نقاط پرت','میانگین و میانه را با داده آلوده مقایسه کنید.', '''a=torch.tensor([0.,1.,2.,20.]); grid=torch.linspace(-1,21,2201)
mse=((grid[:,None]-a)**2).mean(1); mae=(grid[:,None]-a).abs().mean(1)
assert abs(grid[mse.argmin()].item()-5.75)<.02
assert 0.99<=grid[mae.argmin()].item()<=2.01
print(grid[mse.argmin()],grid[mae.argmin()])''','''# TODO: evaluate MSE and MAE over a grid for [0,1,2,20]'''),
('هیوبر','مشتق تابع هیوبر را در دو ناحیه بررسی کنید.', '''r=torch.tensor([-3.,-.5,.5,3.],requires_grad=True)
F.huber_loss(r,torch.zeros_like(r),reduction='sum',delta=1.).backward()
assert torch.allclose(r.grad,torch.tensor([-1.,-.5,.5,1.]))
print(r.grad)''','''# TODO: compute Huber gradients with delta=1'''),
('Softmax و CE','هم‌ارزی CE پایدار و log-softmax و گرادیان دستی را بررسی کنید.', '''z=torch.tensor([[1000.,1001.,1002.],[0.,0.,0.]],dtype=torch.float64,requires_grad=True)
y=torch.tensor([2,0]); ce=F.cross_entropy(z,y,reduction='sum'); manual=-F.log_softmax(z,dim=1)[torch.arange(2),y].sum()
assert torch.allclose(ce,manual); ce.backward()
assert torch.allclose(z.grad,z.detach().softmax(1)-F.one_hot(y,3))
print(ce.item(),z.grad)''','''# TODO: verify cross entropy and p-one_hot gradient'''),
('ژاکوبین','ساختار نیمه‌معین مثبت را از ژاکوبین به دست آورید.', '''z=torch.tensor([.1,1.2,-2.],dtype=torch.float64)
p=z.softmax(0); J=torch.diag(p)-p[:,None]*p[None,:]
actual=torch.autograd.functional.jacobian(lambda a:a.softmax(0),z)
assert torch.allclose(J,actual); assert torch.linalg.eigvalsh(J).min()>-1e-12
print(J,torch.linalg.eigvalsh(J))''','''# TODO: compare analytical and autograd Jacobians'''),
('KL و CE','رابطه آنتروپی متقاطع و KL را عددی بررسی کنید.', '''p=torch.tensor([.2,.3,.5],dtype=torch.float64);q=torch.tensor([.5,.4,.1],dtype=torch.float64)
H=-(p*p.log()).sum(); CE=-(p*q.log()).sum(); KL=F.kl_div(q.log(),p,reduction='sum')
assert torch.allclose(CE-H,KL);print(H,CE,KL)''','''# TODO: compare KL with CE-H'''),
('چندبرچسبی','تفاوت جمع احتمال sigmoid و softmax را نشان دهید.', '''z=torch.tensor([[3.,2.,-1.]])
y=torch.tensor([[1.,1.,0.]])
assert z.sigmoid().sum()>1
assert torch.allclose(z.softmax(1).sum(),torch.tensor(1.))
print(F.binary_cross_entropy_with_logits(z,y))''','''# TODO: compute independent-label BCE'''),
('پواسون و گاوسی چندمتغیره','هزینه پواسون و فاصله ماهالانوبیس را کنترل کنید.', '''from torch.distributions import Poisson, MultivariateNormal
rate=torch.tensor(2.);y=torch.tensor(3.)
assert torch.allclose(-Poisson(rate).log_prob(y),rate-y*rate.log()+torch.lgamma(y+1))
cov=torch.tensor([[1.,.5],[.5,1.]]);r=torch.ones(2);d=r@torch.linalg.solve(cov,r)
assert torch.allclose(d,torch.tensor(4/3));print(d)''','''# TODO: verify Poisson and Mahalanobis formulas'''),
('دما و معیارها','تغییر NLL و ثابت ماندن argmax را بررسی کنید.', '''z=torch.tensor([[2.,0.],[1.,2.],[4.,0.]]);y=torch.tensor([0,1,1])
for t in [.5,1.,2.,4.]:
 assert torch.equal((z/t).argmax(1),z.argmax(1))
 print(t,F.cross_entropy(z/t,y).item(),((z/t).softmax(1)-F.one_hot(y,2)).square().sum(1).mean().item())''','''# TODO: compare NLL/Brier at multiple positive temperatures'''),
('داده واقعی و تقسیم','از داده Digits و تقسیم ثابت استفاده کنید. فقط داده آموزش برای برازش وزن‌ها استفاده می‌شود.', '''from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
d=load_digits();tr,te=train_test_split(np.arange(len(d.target)),test_size=.25,stratify=d.target,random_state=42)
tr,va=train_test_split(tr,test_size=.20,stratify=d.target[tr],random_state=42)
assert not(set(tr)&set(te) or set(tr)&set(va) or set(va)&set(te))
X=torch.tensor(d.data/16,dtype=torch.float32);y=torch.tensor(d.target)
model=torch.nn.Sequential(torch.nn.Linear(64,32),torch.nn.ReLU(),torch.nn.Linear(32,10));opt=torch.optim.Adam(model.parameters(),lr=.01)
for i in range(80):
 opt.zero_grad(); loss=F.cross_entropy(model(X[tr]),y[tr]);loss.backward();opt.step()
with torch.no_grad():print('validation NLL',F.cross_entropy(model(X[va]),y[va]).item(),'test accuracy',(model(X[te]).argmax(1)==y[te]).float().mean().item())''','''# TODO: load Digits, split disjoint train/validation/test, train a fixed MLP''')]
for mode in ['teacher','starter']:
    nb=n.v4.new_notebook(metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'},'language_info':{'name':'python'}})
    nb.cells=[n.v4.new_markdown_cell('# آکادمی رویش AI | XVARNA — فصل ۵\nمدرس: علیرضا خطیبی · Loss functions\n'+('نسخه مدرس با پاسخ‌های اجرایی' if mode=='teacher' else 'نسخه دانشجو: TODOها عمدی‌اند.'))]
    for i,(title,desc,teacher,starter) in enumerate(blocks,1):nb.cells += [n.v4.new_markdown_cell(f'## {i}. {title}\n{desc}'),n.v4.new_code_cell(teacher if mode=='teacher' else starter)]
    n.validate(nb);n.write(nb,P/f'chapter05_{mode}.ipynb')
print('Created 2 notebooks, 12 labs each')
