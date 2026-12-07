"""CPU experiment; no downloads. Train/validation/test splits fixed, three paired seeds."""
from pathlib import Path
import json, math, time
import numpy as np
import torch
from torch import nn
import torch.nn.functional as F
from sklearn.datasets import load_digits, load_diabetes, load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import confusion_matrix
P=Path(__file__).parent
SEEDS=(42,123,2026)
def split(y,classification):
    tr,te=train_test_split(np.arange(len(y)),test_size=.25,random_state=42,stratify=y if classification else None)
    tr,va=train_test_split(tr,test_size=.20,random_state=42,stratify=y[tr] if classification else None)
    return tr,va,te
def stats(z,y):
    p=z.softmax(1); pred=p.argmax(1); conf=p.max(1).values; hit=(pred==y).float(); nll=F.cross_entropy(z,y).item(); brier=((p-F.one_hot(y,p.shape[1]))**2).sum(1).mean().item()
    bins=[]
    for i in range(10):
        mask=(conf>=i/10)&((conf<(i+1)/10) if i<9 else (conf<=1)); n=int(mask.sum()); bins.append(dict(n=n,confidence=float(conf[mask].mean()) if n else 0,accuracy=float(hit[mask].mean()) if n else 0))
    return dict(accuracy=float(hit.mean()),nll=nll,brier=brier,ece=sum(b['n']*abs(b['confidence']-b['accuracy']) for b in bins)/len(y),bins=bins)
def main():
    torch.set_num_threads(1); torch.use_deterministic_algorithms(True)
    report={'protocol':{'seeds':list(SEEDS),'split_seed':42,'epochs':80,'optimizer':'Adam full batch','lr':.01,'temperature_candidates':np.geomspace(.25,4,81).tolist(),'device':'CPU','torch':torch.__version__},'datasets':{},'results':[]}
    browser={}
    for name,loader,methods,k in [('digits',load_digits,['CE','MSE-prob','Smooth-CE'],10),('breast_cancer',load_breast_cancer,['BCE','MSE-prob'],2),('diabetes',load_diabetes,['MSE','MAE','Huber'],0)]:
        ds=loader(); X=ds.data.astype(np.float32); y=ds.target; tr,va,te=split(y,k>0)
        X=(X/16 if name=='digits' else StandardScaler().fit(X[tr]).transform(X)); ym=float(y[tr].mean()) if not k else 0; ys=float(y[tr].std()) if not k else 1
        xt=torch.tensor(X,dtype=torch.float32); yt=torch.tensor(y if k else (y-ym)/ys,dtype=torch.long if k else torch.float32)
        report['datasets'][name]={'train':len(tr),'validation':len(va),'test':len(te),'features':X.shape[1]}
        for seed in SEEDS:
            for method in methods:
                torch.manual_seed(seed); model=nn.Sequential(nn.Linear(X.shape[1],32),nn.ReLU(),nn.Linear(32,10 if k==10 else 1)); opt=torch.optim.Adam(model.parameters(),lr=.01)
                def loss(z,t):
                    if k==10:
                        if method=='MSE-prob':return F.mse_loss(z.softmax(1),F.one_hot(t,10).float())
                        return F.cross_entropy(z,t,label_smoothing=.1 if method=='Smooth-CE' else 0.)
                    z=z[:,0]
                    if k==2:return F.binary_cross_entropy_with_logits(z,t.float()) if method=='BCE' else F.mse_loss(z.sigmoid(),t.float())
                    return {'MSE':F.mse_loss,'MAE':F.l1_loss,'Huber':F.huber_loss}[method](z,t)
                def common(z,t):
                    if k==10:return F.cross_entropy(z,t)
                    if k==2:return F.binary_cross_entropy_with_logits(z[:,0],t.float())
                    return F.mse_loss(z[:,0],t).sqrt()*ys
                hist=[]; start=time.perf_counter()
                for epoch in range(80):
                    opt.zero_grad(); v=loss(model(xt[tr]),yt[tr]); v.backward(); opt.step()
                    with torch.no_grad():hist.append([float(common(model(xt[tr]),yt[tr])),float(common(model(xt[va]),yt[va]))])
                with torch.no_grad():
                    zv=model(xt[va]); z=model(xt[te]); r=dict(dataset=name,method=method,seed=seed,parameters=sum(p.numel() for p in model.parameters()),history=hist,seconds=time.perf_counter()-start)
                    if k:
                        if k==2:zv=torch.cat((torch.zeros_like(zv),zv),1); z=torch.cat((torch.zeros_like(z),z),1)
                        T=min(report['protocol']['temperature_candidates'],key=lambda t:float(F.cross_entropy(zv/t,yt[va])))
                        r.update(raw=stats(z,yt[te]),calibrated=stats(z/T,yt[te]),temperature=T,confusion=confusion_matrix(y[te],z.argmax(1).numpy(),labels=np.arange(k)).tolist())
                        if seed==42:
                            browser.setdefault(name,{})[method]={'logits':z.tolist(),'target':y[te].tolist(),'temperature':T}
                    else:
                        pred=z[:,0].numpy()*ys+ym; err=pred-y[te]; r.update(rmse=float(np.sqrt(np.mean(err**2))),mae=float(np.mean(abs(err))))
                        if seed==42:browser.setdefault(name,{})[method]={'pred':pred.tolist(),'target':y[te].tolist()}
                    report['results'].append(r)
        if name=='digits':
            # Include only a representative, deterministic set of real examples; source credited.
            browser['samples']={'pixels':ds.images[te[:30]].astype(int).tolist(),'targets':y[te[:30]].tolist()}
    (P/'pytorch-results.json').write_text(json.dumps(report,indent=2)); (P/'data.js').write_text('const REAL='+json.dumps(browser,separators=(',',':'))+';\n')
    print('Completed',len(report['results']),'runs')
if __name__=='__main__':main()
