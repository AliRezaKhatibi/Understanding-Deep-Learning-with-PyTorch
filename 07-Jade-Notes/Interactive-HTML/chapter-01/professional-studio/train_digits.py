"""Train two independent native-resolution MLPs; export real samples and weights for offline JS."""
from pathlib import Path
import argparse, gzip, struct, subprocess, urllib.request, hashlib, json, re
import numpy as np
import torch
from torch import nn
from torch.utils.data import TensorDataset, DataLoader
P=Path(__file__).resolve().parent
UCI='https://archive.ics.uci.edu/ml/machine-learning-databases/optdigits/'
MNIST='https://storage.googleapis.com/cvdf-datasets/mnist/'
MNIST_HASH={'train-images-idx3-ubyte.gz':'440fcabf73cc546fa21475e81ea370265605f56be210a4024d2ca8f203523609','train-labels-idx1-ubyte.gz':'3552534a0a558bbed6aed32b30c495cca23d567ec52cac8be1a0730e8010255c','t10k-images-idx3-ubyte.gz':'8d422c7b0a1c1c79245a5bcf07fe86e33eeafee792b84584aec276f5a2dbc4e6','t10k-labels-idx1-ubyte.gz':'f7ae60f92e00ec6debd23a6088c31dbd2371eca3ffa0defaefb259924204aec6'}
def get(root,name,url,download):
 p=root/name
 if not p.exists():
  if not download: raise FileNotFoundError(f'Put {name} in {root}, or use --download')
  root.mkdir(parents=True,exist_ok=True)
  with urllib.request.urlopen(url+name,timeout=90) as r: p.write_bytes(r.read())
 if name in MNIST_HASH and hashlib.sha256(p.read_bytes()).hexdigest()!=MNIST_HASH[name]: raise ValueError(f'MNIST checksum mismatch: {name}')
 return p
def opt(p):
 text=subprocess.check_output(['gzip','-dc',str(p)]).decode('ascii'); lines=[s.strip() for s in text.splitlines() if s.strip()]; X=[];Y=[]; i=0
 while i<len(lines):
  if re.fullmatch('[01]{32}',lines[i]):
   if i+32>=len(lines) or not all(re.fullmatch('[01]{32}',s) for s in lines[i:i+32]) or not re.fullmatch('[0-9]',lines[i+32]): raise ValueError(f'Bad record at {i}')
   X.append([int(c)*255 for s in lines[i:i+32] for c in s]);Y.append(int(lines[i+32]));i+=33
  else:i+=1
 if not X:raise ValueError('No 32x32 original records')
 return np.array(X,np.uint8),np.array(Y,np.int64)
def idx(im,lab):
 a=gzip.decompress(im.read_bytes());b=gzip.decompress(lab.read_bytes());magic,n,h,w=struct.unpack('>IIII',a[:16]);ml,nl=struct.unpack('>II',b[:8]);assert (magic,ml,h,w,n)==(2051,2049,28,28,nl) and len(a)==16+n*h*w and len(b)==8+n
 return np.frombuffer(a[16:],np.uint8).reshape(n,h*w).copy(),np.frombuffer(b[8:],np.uint8).astype(np.int64)
def train(name,side,train_data,test_data,epochs,seed,paths):
 torch.manual_seed(seed);np.random.seed(seed);torch.set_num_threads(2);x,y=train_data;xt,yt=test_data
 assert x.shape==(len(y),side*side) and xt.shape==(len(yt),side*side) and set(y)==set(range(10)) and set(yt)==set(range(10))
 # Fixed validation drawn from training only; external test untouched until final evaluation.
 rng=np.random.default_rng(seed); order=rng.permutation(len(y)); cut=max(1,len(y)//10); va,tr=order[:cut],order[cut:]
 X=torch.from_numpy(x).float()/255;Y=torch.from_numpy(y);T=torch.from_numpy(xt).float()/255;TY=torch.from_numpy(yt)
 model=nn.Sequential(nn.Linear(side*side,64),nn.ReLU(),nn.Linear(64,32),nn.ReLU(),nn.Linear(32,10));optm=torch.optim.Adam(model.parameters(),lr=.001);lossfn=nn.CrossEntropyLoss();hist=[]; best=None; best_acc=-1
 loader=DataLoader(TensorDataset(X[tr],Y[tr]),batch_size=128,shuffle=True,generator=torch.Generator().manual_seed(seed))
 for epoch in range(epochs):
  model.train();total=0
  for a,b in loader:
   optm.zero_grad();loss=lossfn(model(a),b);loss.backward();optm.step();total+=loss.item()*len(a)
  model.eval()
  with torch.no_grad():acc=(model(X[va]).argmax(1)==Y[va]).float().mean().item()
  hist.append({'epoch':epoch+1,'loss':total/len(tr),'val_accuracy':acc})
  if acc>best_acc:best_acc=acc;best={k:v.detach().clone() for k,v in model.state_dict().items()}
 model.load_state_dict(best);model.eval()
 with torch.no_grad():logits=model(T);pred=logits.argmax(1);acc=(pred==TY).float().mean().item();cm=torch.bincount(TY*10+pred,minlength=100).reshape(10,10).tolist()
 # Stratified held-out examples for browser, independent of training.
 samples=[]
 for k in range(10):
  for j in np.flatnonzero(yt==k)[:20]:samples.append({'id':int(j),'label':k,'pixels':xt[j].tolist(),'logits':logits[j].tolist()})
 layers=[{'w':l.weight.detach().numpy().round(8).tolist(),'b':l.bias.detach().numpy().round(8).tolist()} for l in model if isinstance(l,nn.Linear)]
 return {'name':name,'side':side,'layers':layers,'architecture':[side*side,64,32,10],'samples':samples,'train_count':len(tr),'validation_count':len(va),'test_count':len(yt),'test_accuracy':acc,'history':hist,'confusion':cm,'seed':seed,'source_hashes':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},'torch_version':torch.__version__}
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--data',type=Path,default=P/'data');ap.add_argument('--download',action='store_true');ap.add_argument('--epochs',type=int,default=15);ap.add_argument('--out',type=Path,default=P/'digit-models.json');a=ap.parse_args()
 ps=[get(a.data,n,UCI,a.download) for n in ['optdigits-orig.tra.Z','optdigits-orig.windep.Z']];tr,te=map(opt,ps); assert len(tr[1])>1000 and len(te[1])>1000
 ms=[get(a.data,n,MNIST,a.download) for n in MNIST_HASH];mtr=idx(*ms[:2]);mte=idx(*ms[2:]);assert len(mtr[1])==60000 and len(mte[1])==10000
 result={'optdigits':train('UCI Optdigits — native 32×32',32,tr,te,a.epochs,42,ps),'mnist':train('MNIST — native 28×28',28,mtr,mte,a.epochs,42,ms)}
 a.out.write_text(json.dumps(result,separators=(',',':')),encoding='utf-8');print({k:{'test_accuracy':v['test_accuracy'],'train':v['train_count'],'test':v['test_count']} for k,v in result.items()})
if __name__=='__main__':main()
