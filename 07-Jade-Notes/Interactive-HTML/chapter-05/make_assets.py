from pathlib import Path
import json, math, io
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
P=Path(__file__).parent; A=P/'assets'; A.mkdir(exist_ok=True)
R=json.loads((P/'pytorch-results.json').read_text()); D=json.loads((P/'data.js').read_text().split('=',1)[1].strip().rstrip(';'))
plt.rcParams.update({'figure.facecolor':'#fffdf9','axes.facecolor':'#fbfcfa','axes.edgecolor':'#789388','axes.labelcolor':'#20352f','text.color':'#20352f','font.size':10,'axes.grid':True,'grid.alpha':.22,'savefig.dpi':135})
colors=['#16866b','#b58a36','#4d8ac9','#b75973'];x=np.linspace(-6,6,240)
def plot(name,title,xlab,ylab,series):
    fig,ax=plt.subplots(figsize=(7,3.8));
    for i,(label,xx,yy) in enumerate(series):ax.plot(xx,yy,label=label,color=colors[i%len(colors)],lw=2)
    ax.set(title=title,xlabel=xlab,ylabel=ylab);ax.legend(loc='best');fig.tight_layout();fig.savefig(A/(name+'.png'));plt.close(fig)
def gauss(x,m,s):return np.exp(-.5*((x-m)/s)**2)/(np.sqrt(2*np.pi)*s)
def gif(name,title,xlab,ylab,series_fn,vals):
    frames=[]
    for v in vals:
        fig,ax=plt.subplots(figsize=(6,3.3),dpi=90)
        for i,(label,xx,yy) in enumerate(series_fn(v)):ax.plot(xx,yy,label=label,color=colors[i%len(colors)],lw=2)
        ax.set(title=f'{title} | parameter = {v:.2f}',xlabel=xlab,ylabel=ylab);ax.legend(loc='best');fig.tight_layout();buf=io.BytesIO();fig.savefig(buf,format='png',dpi=90);plt.close(fig);buf.seek(0);frames.append(Image.open(buf).convert('RGB'))
    frames[len(frames)//2].save(A/(name+'.png'));frames[0].save(A/(name+'.gif'),save_all=True,append_images=frames[1:],duration=190,loop=0,optimize=True)
p=np.linspace(.01,.99,240)
gif('gaussian','Gaussian scale','y','Density',lambda s:[('normal',x,gauss(x,0,s))],np.linspace(.35,2.4,16))
gif('likelihood','Bernoulli likelihood','p','Likelihood',lambda k:[('likelihood',p,p**int(k)*(1-p)**(10-int(k)))],np.arange(11))
gif('robust','Robust loss','Residual','Loss',lambda d:[('Huber',x,np.where(abs(x)<=d,x*x/2,d*(abs(x)-d/2))),('Half squared',x,x*x/2)],np.linspace(.3,3,14))
gif('hetero','Predictive intervals','x','y',lambda s:[('mean',x,x),('upper',x,x+1.96*(.3+s*abs(x))),('lower',x,x-1.96*(.3+s*abs(x)))],np.linspace(0,1.3,14))
gif('bce','Binary logits','z','Loss',lambda y:[('BCE',x,np.maximum(x,0)-x*y+np.log1p(np.exp(-abs(x)))),('MSE',x,(1/(1+np.exp(-x))-y)**2)],np.linspace(0,1,13))
gif('mixture','Gaussian mixture','y','Density',lambda d:[('mixture',x,.5*gauss(x,-d,1)+.5*gauss(x,d,1))],np.linspace(0,3.5,15))
gif('focal','Focal loss','p true','Loss',lambda g:[('Focal',p,-(1-p)**g*np.log(p)),('CE',p,-np.log(p))],np.linspace(0,4,15))
gif('entropy','Cross entropy and entropy','q','Loss',lambda a:[('CE(P,Q)',p,-a*np.log(p)-(1-a)*np.log(1-p)),('H(Q)',p,-p*np.log(p)-(1-p)*np.log(1-p))],np.linspace(.1,.9,15))
gif('temperature','Temperature and confidence','logit difference','Probability',lambda t:[('scaled sigmoid',x,1/(1+np.exp(-x/t))),('T=1',x,1/(1+np.exp(-x)))],np.linspace(.3,3,15))
# actual training traces, held-out predictions and data samples
for name in ['digits','breast_cancer','diabetes']:
    rows=[r for r in R['results'] if r['dataset']==name];methods=list(dict.fromkeys(r['method'] for r in rows)); series=[]
    for m in methods:
        hist=np.array([r['history'] for r in rows if r['method']==m]);series.append((m,np.arange(1,hist.shape[1]+1),hist[:,:,1].mean(0)))
    plot(name+'-learning',name+' — validation (3-seed mean)','Epoch','RMSE' if name=='diabetes' else 'NLL',series)
fig,axs=plt.subplots(3,10,figsize=(11,3.8));
for i,ax in enumerate(axs.flat):ax.imshow(D['samples']['pixels'][i],cmap='gray',vmin=0,vmax=16,interpolation='nearest');ax.set_title(str(D['samples']['targets'][i]),fontsize=9);ax.axis('off')
fig.suptitle('Real held-out handwritten digits (UCI / scikit-learn)');fig.tight_layout();fig.savefig(A/'digits-samples.png');plt.close(fig)
for name,method in [('digits','CE'),('breast_cancer','BCE')]:
    r=next(r for r in R['results'] if r['dataset']==name and r['method']==method and r['seed']==42);fig,ax=plt.subplots(figsize=(6,5));mat=np.array(r['confusion']);im=ax.imshow(mat,cmap='Greens');
    for i,j in np.ndindex(mat.shape):ax.text(j,i,str(mat[i,j]),ha='center',va='center',color='white' if mat[i,j]>mat.max()/2 else '#20352f',fontsize=8)
    ax.set(title=name+' — held-out confusion matrix',xlabel='Predicted class',ylabel='True class');ax.set_xticks(range(len(mat)));ax.set_yticks(range(len(mat)));fig.colorbar(im,ax=ax);fig.tight_layout();fig.savefig(A/(name+'-confusion.png'));plt.close(fig)
    series=[('Ideal',np.array([0,1]),np.array([0,1]))]
    for key in ['raw','calibrated']:
        bs=[b for b in r[key]['bins'] if b['n']];series.append((key,[b['confidence'] for b in bs],[b['accuracy'] for b in bs]))
    plot(name+'-reliability',name+' — calibration (seed 42)','Confidence','Accuracy',series)
fig,ax=plt.subplots(figsize=(6.8,4));
for i,(m,r) in enumerate(D['diabetes'].items()):ax.scatter(r['target'],r['pred'],s=12,alpha=.55,label=m,color=colors[i]);
ax.plot([0,350],[0,350],'--',color='#777');ax.set(title='Diabetes — held-out predictions (seed 42)',xlabel='Observed target',ylabel='Predicted target');ax.legend();fig.tight_layout();fig.savefig(A/'diabetes-scatter.png');plt.close(fig)
# Animation from recorded validation NLL (not retraining/interpolation).
frames=[]; rows=[r for r in R['results'] if r['dataset']=='digits' and r['seed']==42]
for end in range(5,81,5):
    fig,ax=plt.subplots(figsize=(6,3.3),dpi=90)
    for i,r in enumerate(rows):ax.plot(np.arange(1,end+1),np.array(r['history'])[:end,1],label=r['method'],color=colors[i]);
    ax.set(xlim=(1,80),ylim=(0,2.5),title=f'Recorded validation NLL — epoch {end}',xlabel='Epoch',ylabel='NLL');ax.legend();fig.tight_layout();buf=io.BytesIO();fig.savefig(buf,format='png');plt.close(fig);buf.seek(0);frames.append(Image.open(buf).convert('RGB'))
frames[-1].save(A/'real-training.png');frames[0].save(A/'real-training.gif',save_all=True,append_images=frames[1:],duration=240,loop=0,optimize=True)
print('Assets:',len(list(A.iterdir())))
