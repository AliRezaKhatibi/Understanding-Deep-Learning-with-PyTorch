"""Original chapter 4 numerical checks. No external dependencies."""
def relu(x): return max(0.,x)
def tent(x): return 2*relu(x)-4*relu(x-.5)+2*relu(x-1)
def compose(x,k):
    for _ in range(k): x=tent(x)
    return x
def dense(x,W,b,activation=True):
    assert len(W)==len(b) and all(len(row)==len(x) for row in W)
    z=[sum(a*v for a,v in zip(row,x))+c for row,c in zip(W,b)]
    return [relu(t) for t in z] if activation else z
def parameters(widths): return sum((a+1)*b for a,b in zip(widths,widths[1:]))
if __name__=='__main__':
    assert tent(.25)==.5 and tent(.5)==1 and tent(.75)==.5
    assert compose(.125,3)==1
    assert dense([2,-1],[[1,2],[-1,1]],[1,2])==[1,0]
    assert parameters([2,4,3,1])==31
    for k in range(1,7):
        assert all(abs(compose(i/2**k,k)-(i%2))<1e-10 for i in range(2**k+1))
    print('PASS: tent composition, 6 depth identities, dense layer, parameter count')
