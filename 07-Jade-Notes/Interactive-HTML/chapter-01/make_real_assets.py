from pathlib import Path
import base64, json, io
import numpy as np
from PIL import Image, ImageEnhance
from skimage import data, restoration
from sklearn.datasets import load_digits, load_iris
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
P=Path(__file__).parent; A=P/'assets'; A.mkdir(exist_ok=True)
def image(name,im):
 im.save(A/name,quality=88,optimize=True);return 'data:image/'+('gif' if name.endswith('.gif') else 'jpeg' if name.endswith('.jpg') else 'png')+';base64,'+base64.b64encode((A/name).read_bytes()).decode()
coffee=Image.fromarray(data.coffee());coffee.thumbnail((480,320));coins=Image.fromarray(data.coins());coins.thumbnail((384,303));rocket=Image.fromarray(data.rocket());rocket.thumbnail((480,320))
asset={k:image(k+'.jpg',v.convert('RGB')) for k,v in [('coffee',coffee),('coins',coins),('rocket',rocket)]}
# Controlled synthetic perturbations of a real photograph.
frames=[ImageEnhance.Brightness(coffee.resize((360,240))).enhance(f) for f in [1,.85,.7,.55,.4,.25,.4,.55,.7,.85,1]]
frames[0].save(A/'lighting.gif',save_all=True,append_images=frames[1:],duration=190,loop=0,optimize=True)
asset['lighting']='data:image/gif;base64,'+base64.b64encode((A/'lighting.gif').read_bytes()).decode()
# Actual biharmonic reconstruction (not a generative model).
a=np.asarray(coffee.resize((240,160))).astype(float)/255; mask=np.zeros(a.shape[:2],bool);mask[65:105,98:145]=True
masked=a.copy();masked[mask]=0; rec=restoration.inpaint_biharmonic(masked,mask,channel_axis=-1);rec=np.clip(rec,0,1)
ims=[Image.fromarray(np.uint8(x*255)) for x in [a,masked,rec]]
for k,v in zip(['original','masked','restored'],ims):asset[k]=image(k+'.jpg',v)
ims[0].save(A/'inpaint.gif',save_all=True,append_images=ims[1:],duration=[1000,1200,1800],loop=0,optimize=True)
asset['inpaint']='data:image/gif;base64,'+base64.b64encode((A/'inpaint.gif').read_bytes()).decode()
# Real dataset with fixed stratified split; train only on train.
d=load_digits(); X=d.data/16; y=d.target; it,iv=train_test_split(np.arange(len(y)),test_size=.25,stratify=y,random_state=42); model=LogisticRegression(max_iter=1200,random_state=42).fit(X[it],y[it]); pred=model.predict(X[iv]);
# 450 held-out samples for reproducible browser corruption evaluation.
asset['digits']={'x':d.data[iv].astype(int).tolist(),'y':y[iv].astype(int).tolist(),'w':model.coef_.round(10).tolist(),'b':model.intercept_.round(10).tolist(),'train':len(it),'test':len(iv),'accuracy':float(accuracy_score(y[iv],pred))}
i=load_iris();asset['iris']={'x':i.data.tolist(),'y':i.target.tolist(),'features':i.feature_names}
(P/'real-data.js').write_text('const REAL='+json.dumps(asset,separators=(',',':'))+';\n',encoding='utf-8'); print('digits',len(it),len(iv),asset['digits']['accuracy'],'media',len(asset))
(P/'real-data-report.json').write_text(json.dumps({'digits_train':len(it),'digits_test':len(iv),'digits_accuracy':asset['digits']['accuracy'],'seed':42,'inpaint_mask_mae':float(np.abs(a[mask]-rec[mask]).mean()),'sources':['https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_digits.html','https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_iris.html','https://scikit-image.org/docs/stable/api/skimage.data.html']},indent=2))
