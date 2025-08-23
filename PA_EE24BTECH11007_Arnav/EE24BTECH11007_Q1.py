import numpy as np
import matplotlib.pyplot as plt

M=10000
AverageWindow=8
N=50

X=np.random.normal(0,1,(M,N))
#print(X)

def MovingAverage(X,AW):
    M,N=X.shape
    Y=np.zeros((M,N-AW+1))
    for i in range(AW,N):
        Y[:,i-AW]=np.sum(X[:,i-AW:i],axis=1)/AW
    #print(Y)
    return Y

Y=MovingAverage(X,AverageWindow)

uY=np.sum(Y,axis=0)/M
#print(uY)

#print(Y.shape)

n=np.arange(AverageWindow,N+1)

plt.plot(n,uY)
def autocov(Y,delta):
    m,n=np.shape(Y)
    if(delta>n):
        return 0
    else:
        return np.mean(Y[:,:n-delta]*Y[:,delta:])

Cov=[autocov(Y,d) for d in range(1,N-AverageWindow)]
print(Cov) #This is CY(delta) for all delta




plt.show()
