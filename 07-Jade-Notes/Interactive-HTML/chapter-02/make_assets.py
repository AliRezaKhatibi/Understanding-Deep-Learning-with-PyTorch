import json,base64,io
from pathlib import Path
import numpy as np
from sklearn.datasets import load_diabetes,load_iris,load_digits
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression,LinearRegression
from sklearn.metrics import accuracy_score,mean_squared_error
from skimage import data
from PIL import Image
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).parent;a=p/'assets';a.mkdir(exist_ok=True)
d=load_diabetes(); ix=np.arange(len(d.target));tr,te=train_test_split(ix,test_size=.25,random_state=42); x=d.data[:,2]*20;y=d.target/100; m=LinearRegression().fit(x[tr,None],y[tr]);
ir=load_iris();di=load_digits();dt,dv=train_test_split(np.arange(len(di.target)),test_size=.25,random_state=42,stratify=di.target);clf=LogisticRegression(max_iter=2000).fit(di.data[dt]/16,di.target[dt]);acc=accuracy_score(di.target[dv],clf.predict(di.data[dv]/16));
obj={'diabetes':[[round(float(x[i]),6),round(float(y[i]),4),int(i in te)] for i in ix],'iris':[[*map(float,row),int(t)] for row,t in zip(ir.data,ir.target)],'digits':{'samples':[[di.data[i].astype(int).tolist(),int(di.target[i])] for i in dv[:60]],'coef':clf.coef_.tolist(),'bias':clf.intercept_.tolist(),'accuracy':acc,'train':len(dt),'test':len(dv)}}
Image.fromarray(data.astronaut()).resize((360,360)).save(a/'astronaut.jpg',quality=90)
# original animations of measured-data fit and independent residuals
b,w=0.,0.; frames=[];history=[]
for k in range(41):
 pred=b+w*x[tr];e=pred-y[tr];history.append((b,w,float(np.mean(e**2))));b-=.12*2*e.mean();w-=.12*2*(e*x[tr]).mean()
for k in list(range(0,16,2))+[20,25,30,40]:
 b,w,l=history[k];fig,ax=plt.subplots(figsize=(6,3),dpi=95);ax.scatter(x[tr],y[tr],s=7,c='#167b65',alpha=.5,label='Train');ax.scatter(x[te],y[te],s=7,c='#b58a36',alpha=.55,label='Test');z=np.linspace(x.min(),x.max(),80);ax.plot(z,b+w*z,c='#142f38',lw=2);ax.set(xlabel='Scaled BMI feature',ylabel='Target / 100',title=f'Gradient descent | step {k} | train MSE {l:.3f}',ylim=(0,4));ax.legend(loc='upper left',fontsize=8);fig.tight_layout();buf=io.BytesIO();fig.savefig(buf,format='png');plt.close(fig);buf.seek(0);frames.append(Image.open(buf).convert('RGB'))
frames[0].save(a/'diabetes-fit.gif',save_all=True,append_images=frames[1:],duration=450,loop=0)
frames=[]
for j in range(10):
 row,t=obj['digits']['samples'][j];im=np.array(row).reshape(8,8);fig,ax=plt.subplots(figsize=(4.5,2.4),dpi=95);ax.imshow(im,cmap='gray',vmin=0,vmax=16);ax.set_title(f'Observed digit: {t} | predicted: {clf.predict(np.array(row)[None]/16)[0]}');ax.axis('off');fig.tight_layout();buf=io.BytesIO();fig.savefig(buf,format='png');plt.close(fig);buf.seek(0);frames.append(Image.open(buf).convert('RGB'))
frames[0].save(a/'digits.gif',save_all=True,append_images=frames[1:],duration=800,loop=0)
# real-data residual plot animation: vary slope around OLS solution
frames=[]
for delta in np.linspace(-.8,.8,11):
 fig,ax=plt.subplots(figsize=(5.5,3),dpi=90);r=y[te]-(m.intercept_+(m.coef_[0]+delta)*x[te]);ax.scatter(x[te],r,s=12,c='#167b65');ax.axhline(0,color='#b58a36');ax.set(xlabel='Scaled BMI feature',ylabel='Observed - predicted',title=f'Test residuals | slope offset {delta:+.2f}',ylim=(-3,3));fig.tight_layout();buf=io.BytesIO();fig.savefig(buf,format='png');plt.close(fig);buf.seek(0);frames.append(Image.open(buf).convert('RGB'))
frames[0].save(a/'residuals.gif',save_all=True,append_images=frames[1:],duration=350,loop=0)
(p/'data.js').write_text('const REAL='+json.dumps(obj,separators=(',',':'))+';',encoding='utf8')
(p/'real-data-report.json').write_text(json.dumps({'diabetes':{'n':len(ix),'train':len(tr),'test':len(te),'scaled_bmi_slope':float(m.coef_[0]),'intercept':float(m.intercept_),'test_mse_scaled':mean_squared_error(y[te],m.predict(x[te,None]))},'digits':{'train':len(dt),'test':len(dv),'accuracy':acc}},indent=2))
