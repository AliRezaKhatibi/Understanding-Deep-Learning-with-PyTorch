# Chapter 1 | Linear regression from examples
# Pure Python; runnable in the browser or locally
x = [1, 2, 3, 4]
y = [55, 65, 75, 85]
mx = sum(x) / len(x)
my = sum(y) / len(y)
w = sum((a-mx)*(b-my) for a,b in zip(x,y)) / sum((a-mx)**2 for a in x)
b = my - w*mx
pred = [w*a+b for a in x]
mae = sum(abs(a-b_) for a,b_ in zip(pred,y)) / len(y)
print(f'w = {w:.2f}, b = {b:.2f}')
print(f'MAE = {mae:.2f}')
print(f'Prediction at 2.5 hours: {w*2.5+b:.2f}')
