# Run locally / Colab with PyTorch installed
import torch
from torch import nn

torch.manual_seed(42)
x = torch.tensor([[1.], [2.], [3.], [4.]])
y = torch.tensor([[55.], [65.], [75.], [85.]])
# Standardizing input makes optimization easier
mu, std = x.mean(), x.std(unbiased=False)
xn = (x - mu) / std
model = nn.Linear(1, 1)
optimizer = torch.optim.SGD(model.parameters(), lr=0.1)
for epoch in range(150):
    loss = ((model(xn) - y)**2).mean()
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()
with torch.no_grad():
    print('MSE:', ((model(xn)-y)**2).mean().item())
    print('Prediction:', model((torch.tensor([[2.5]])-mu)/std).item())
