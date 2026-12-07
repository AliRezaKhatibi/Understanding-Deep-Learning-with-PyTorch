import json
from pathlib import Path
import numpy as np
from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, mean_absolute_error
x=np.array([0.,1.,2.]);y=np.array([1.,3.,4.]);b=w=0.
for _ in range(500):
 e=b+w*x-y;db=2*e.mean();dw=2*(x*e).mean();b,w=b-.1*db,w-.1*dw
assert np.allclose([b,w],[7/6,1.5],atol=1e-6)
d=load_diabetes();Xtr,Xte,ytr,yte=train_test_split(d.data,d.target,test_size=.25,random_state=42)
preds={'mean':np.full(len(yte),ytr.mean()),'bmi':LinearRegression().fit(Xtr[:,2:3],ytr).predict(Xte[:,2:3]),'all':LinearRegression().fit(Xtr,ytr).predict(Xte)}
report={'analytic_check':{'b':b,'w':w,'mse':float(np.mean((b+w*x-y)**2))},'real_project_raw_target_units':{k:{'mse':mean_squared_error(yte,v),'mae':mean_absolute_error(yte,v),'rmse':mean_squared_error(yte,v)**.5} for k,v in preds.items()}}
print(json.dumps(report,indent=2))
if __name__=='__main__': Path(__file__).with_name('python-results.json').write_text(json.dumps(report,indent=2))
