from pathlib import Path
import json, warnings, numpy as np
from sklearn.datasets import load_digits, load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import confusion_matrix
from sklearn.exceptions import ConvergenceWarning
from PIL import Image
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).parent
warnings.filterwarnings('ignore',category=ConvergenceWarning)
def train(X,y,width,scale=False):
 a,b=train_test_split(np.arange(len(y)),test_size=.25,random_state=42,stratify=y)
 scaler=StandardScaler().fit(X[a]) if scale else None
 X=scaler.transform(X) if scale else X
 model=MLPClassifier(hidden_layer_sizes=(width,),activation='relu',solver='adam',max_iter=400,random_state=42,alpha=.001).fit(X[a],y[a]);pred=model.predict(X[b]);return model,a,b,scaler,{'train':len(a),'test':len(b),'correct':int((pred==y[b]).sum()),'accuracy':float((pred==y[b]).mean()),'cm':confusion_matrix(y[b],pred).tolist()}
def params(m):return {'w':m.coefs_[0].tolist(),'b':m.intercepts_[0].tolist(),'v':m.coefs_[1].tolist(),'c':m.intercepts_[1].tolist()}
d=load_digits(); m,a,b,_ ,dr=train(d.data/16,d.target,24); D={'net':params(m),'samples':[[d.data[j].astype(int).tolist(),int(d.target[j])] for j in b],**dr}
i=load_iris(); m,a,b,sc,ir=train(i.data[:,2:4],i.target,8,True); I={'net':params(m),'mean':sc.mean_.tolist(),'scale':sc.scale_.tolist(),'samples':[[*row.tolist(),int(t),int(j in set(b))] for j,(row,t) in enumerate(zip(i.data[:,2:4],i.target))],**ir}
(p/'data.js').write_text('const REAL='+json.dumps({'digits':D,'iris':I},separators=(',',':'))+';',encoding='utf8');(p/'real-data-report.json').write_text(json.dumps({'digits':dr,'iris':ir,'split':'stratified 75/25 seed 42; scaler fit training only'},indent=2))
plt.rcParams.update({'axes.facecolor':'#fffdf9','figure.facecolor':'#f5f0e9','axes.spines.top':False,'axes.spines.right':False})
def frames(name,n,draw):
 out=[]
 for k in range(n):
  fig,ax=plt.subplots(figsize=(6,3),dpi=85);draw(ax,k);fig.tight_layout();fig.canvas.draw();out.append(Image.fromarray(np.asarray(fig.canvas.buffer_rgba()).copy()).convert('RGB'));plt.close(fig)
 out[0].save(p/'assets'/f'{name}.gif',save_all=True,append_images=out[1:],duration=190,loop=0,optimize=True)
x=np.linspace(-2,2,240)
def hinge(ax,k):
 t=-1.5+3*k/15;ax.plot(x,x-t,'--',color='#b58a36',label='Affine');ax.plot(x,np.maximum(0,x-t),color='#16866b',lw=3,label='ReLU');ax.axvline(t,color='#356b98',alpha=.6);ax.set(xlim=(-2,2),ylim=(-4,4),title='Moving the ReLU breakpoint',xlabel='x',ylabel='Activation');ax.legend(loc='upper left')
frames('relu-breakpoint',16,hinge)
def approx(ax,k):
 n=k+2;t=np.linspace(-2,2,n+1);ax.plot(x,np.sin(2*x),'--',color='#b58a36',label='Target');ax.plot(t,np.sin(2*t),'o-',color='#16866b',label='ReLU spline');ax.set(xlim=(-2,2),ylim=(-1.2,1.2),title=f'Piecewise linear approximation: {n} intervals',xlabel='x',ylabel='y');ax.legend(loc='lower right')
frames('approximation',17,approx)
def digit(ax,k):
 row,t=D['samples'][k];h=np.maximum(0,np.array(row)/16@np.array(D['net']['w'])+D['net']['b']);z=h@np.array(D['net']['v'])+D['net']['c'];ax.imshow(np.array(row).reshape(8,8),cmap='gray',vmin=0,vmax=16);ax.set_title(f'Held-out digit: {t} | MLP: {z.argmax()}');ax.axis('off')
frames('digit-inference',15,digit)
def iris(ax,k):
 xx=np.linspace(.7,7,90); yy=np.linspace(0,2.7,90);g=np.stack(np.meshgrid(xx,yy),-1);z=(g-sc.mean_)/sc.scale_;h=np.maximum(0,z@np.array(I['net']['w'])+I['net']['b']);logits=h@np.array(I['net']['v'])+I['net']['c'];ax.contourf(xx,yy,logits.argmax(-1),levels=[-.5,.5,1.5,2.5],colors=['#e6c77e','#8fcdb8','#a7bce2'],alpha=.45);ax.scatter(i.data[:,2],i.data[:,3],c=i.target,cmap='viridis',s=12,edgecolor='none');j=b[k];ax.scatter(*i.data[j,2:4],s=110,facecolor='none',edgecolor='#a33e39',lw=2);ax.set(title='Iris shallow MLP: held-out sample',xlabel='Petal length (cm)',ylabel='Petal width (cm)')
frames('iris-boundaries',14,iris)
print(dr,ir)
