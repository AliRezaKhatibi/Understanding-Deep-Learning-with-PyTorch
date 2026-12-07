"""CPU experiment: shallow MLP, fixed train/test split, no test-guided tuning."""
import json
from pathlib import Path
import torch
from torch import nn
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split

torch.manual_seed(42)
torch.set_num_threads(1)
X, y = load_digits(return_X_y=True)
X = torch.tensor(X / 16, dtype=torch.float32)
y = torch.tensor(y, dtype=torch.long)
a,b = train_test_split(list(range(len(y))),test_size=.25,random_state=42,stratify=y.numpy())
model = nn.Sequential(nn.Linear(64,24), nn.ReLU(), nn.Linear(24,10))
optimizer = torch.optim.Adam(model.parameters(),lr=.01)
criterion = nn.CrossEntropyLoss()
losses=[]
for epoch in range(160):
    model.train()
    optimizer.zero_grad()
    loss = criterion(model(X[a]),y[a])
    loss.backward()
    optimizer.step()
    losses.append(float(loss.detach()))
model.eval()
with torch.no_grad():
    logits=model(X[b]);pred=logits.argmax(dim=1)
    correct=int((pred==y[b]).sum())
    report={'train':len(a),'test':len(b),'correct':correct,'accuracy':correct/len(b),'parameters':sum(p.numel() for p in model.parameters()),'initial_loss':losses[0],'final_loss':losses[-1],'epochs':160,'device':'cpu','seed':42}
assert report['parameters']==1810 and logits.shape==(450,10) and losses[-1]<losses[0]
print(json.dumps(report,indent=2))
if __name__=='__main__':
    Path(__file__).with_name('pytorch-results.json').write_text(json.dumps(report,indent=2))
