"""Pure Python: exact hinge spline and forward propagation."""
def relu(z):
    return max(0.0, z)

def forward(x):
    h = [relu(x + 1), relu(-x - .3), relu(.5*x - 1)]
    return .2 + h[0] - h[1] + 2*h[2]

def spline(x, knots, values):
    slopes = [(b-a)/(v-u) for u,v,a,b in zip(knots,knots[1:],values,values[1:])]
    return values[0] + slopes[0]*relu(x-knots[0]) + sum((slopes[j]-slopes[j-1])*relu(x-knots[j]) for j in range(1,len(slopes)))

assert abs(forward(2) - 3.2) < 1e-12
assert all(abs(spline(x,[0,1,2],[0,1,4])-y)<1e-12 for x,y in [(0,0),(1,1),(2,4)])
print('forward(2) =', forward(2))
print('spline(1.5) =', spline(1.5,[0,1,2],[0,1,4]))
print('XOR:', [relu(a-b)/2+relu(b-a)/2 for a,b in [(-1,-1),(-1,1),(1,-1),(1,1)]])
