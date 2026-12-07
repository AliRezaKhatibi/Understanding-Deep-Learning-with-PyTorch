"""CPU experiment: common split and optimizer; 3 seeds, shallow/deep models.
No test-based model selection. Standard sklearn Digits data (UCI)."""
import json, pathlib
import numpy as np
import torch
from torch import nn
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix
P=pathlib.Path(__file__).parent

def run():
    torch.set_num_threads(1)
    X,y=load_digits(return_X_y=True); X=X.astype('float32')/16
    train,test=train_test_split(np.arange(len(y)),test_size=.25,stratify=y,random_state=42)
    train,val=train_test_split(train,test_size=.2,stratify=y[train],random_state=42)
    X=torch.tensor(X); y=torch.tensor(y,dtype=torch.long)
    torch.use_deterministic_algorithms(True)
    results=[]; models={}
    for seed in [42,123,2026]:
        for name,widths in [('shallow',[64,32,10]),('deep',[64,27,17,10])]:
            torch.manual_seed(seed)
            layers=[]
            for i,(a,b) in enumerate(zip(widths,widths[1:])):
                layers.append(nn.Linear(a,b))
                if i<len(widths)-2: layers.append(nn.ReLU())
            model=nn.Sequential(*layers); opt=torch.optim.Adam(model.parameters(),lr=.005); loss=nn.CrossEntropyLoss(); hist=[]
            for epoch in range(60):
                model.train(); opt.zero_grad(); L=loss(model(X[train]),y[train]); L.backward(); opt.step()
                with torch.no_grad(): hist.append([float(loss(model(X[train]),y[train])),float(loss(model(X[val]),y[val]))])
            with torch.no_grad():
                pred=model(X[test]).argmax(1).numpy(); truth=y[test].numpy(); acc=float((pred==truth).mean())
            row=dict(name=name,seed=seed,widths=widths,parameters=sum(p.numel() for p in model.parameters()),accuracy=acc,history=hist,confusion=confusion_matrix(truth,pred,labels=list(range(10))).tolist())
            results.append(row)
            if seed==42:
                models[name]=[dict(W=l.weight.detach().tolist(),b=l.bias.detach().tolist()) for l in model if isinstance(l,nn.Linear)]
    report=dict(source='sklearn.datasets.load_digits / UCI Optical Recognition of Handwritten Digits',split_seed=42,train=len(train),validation=len(val),test=len(test),epochs=60,optimizer='Adam, lr=0.005, full batch',results=results,torch_version=torch.__version__,note='Near-matched parameter budgets: 2410 vs 2411. Widths differ; no general causal claim about depth.')
    (P/'pytorch-results.json').write_text(json.dumps(report,indent=2))
    data=dict(report=report,models=models,samples=[dict(x=X[i].tolist(),y=int(y[i])) for i in test])
    (P/'data.js').write_text('const REAL='+json.dumps(data,separators=(',',':'))+';')
    (P/'real-data-report.json').write_text(json.dumps({k:v for k,v in report.items() if k!='results'},indent=2))
    return report
if __name__=='__main__':
    r=run(); print([(x['name'],x['seed'],round(x['accuracy'],4)) for x in r['results']])
