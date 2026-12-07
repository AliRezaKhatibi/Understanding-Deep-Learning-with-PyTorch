import json
from pathlib import Path
import torch
from torch import nn
X=torch.tensor([[0.],[1.],[2.]]); y=torch.tensor([[1.],[3.],[4.]])
model=nn.Linear(1,1)
with torch.no_grad(): model.weight.zero_();model.bias.zero_()
optimizer=torch.optim.SGD(model.parameters(),lr=.1); criterion=nn.MSELoss()
for step in range(500):
 optimizer.zero_grad();loss=criterion(model(X),y);loss.backward();optimizer.step()
model.eval()
with torch.no_grad(): result={'b':model.bias.item(),'w':model.weight.item(),'mse':criterion(model(X),y).item(),'torch':torch.__version__,'device':'cpu'}
assert abs(result['b']-7/6)<1e-5 and abs(result['w']-1.5)<1e-5
print(json.dumps(result,indent=2));Path(__file__).with_name('pytorch-results.json').write_text(json.dumps(result,indent=2))
