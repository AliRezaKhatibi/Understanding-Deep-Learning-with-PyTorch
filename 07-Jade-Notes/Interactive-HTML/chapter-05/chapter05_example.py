"""Pure Python reference functions, executable offline."""
import math

def bce_logits(z,y):
    return max(z,0)-z*y+math.log1p(math.exp(-abs(z)))

def logsumexp(z):
    m=max(z)
    return m+math.log(sum(math.exp(v-m) for v in z))

def softmax(z):
    m=max(z); e=[math.exp(v-m) for v in z]; s=sum(e)
    return [v/s for v in e]

def ce(z,c):
    # Center before subtracting to avoid cancellation for huge common shifts.
    m=max(z)
    return math.log(sum(math.exp(v-m) for v in z))-(z[c]-m)

def normal_nll(y,mu,variance):
    if variance<=0:raise ValueError('variance must be positive')
    return .5*(math.log(2*math.pi*variance)+(y-mu)**2/variance)

def huber(r,delta=1):
    if delta<=0:raise ValueError('delta must be positive')
    return .5*r*r if abs(r)<=delta else delta*(abs(r)-.5*delta)

def main():
    assert bce_logits(1000,0)==1000
    assert bce_logits(-1000,1)==1000
    assert bce_logits(1000,1)==0
    assert abs(sum(softmax([1000,1001,1002]))-1)<1e-12
    assert abs(ce([1000,1001,1002],2)-ce([0,1,2],2))<1e-12
    assert huber(3)==2.5
    assert abs(normal_nll(0,0,1)-.5*math.log(2*math.pi))<1e-12
    print('7 reference assertions passed.')
    print('Example softmax:',softmax([0,1,2]),'CE:',ce([0,1,2],2))
if __name__=='__main__':main()
