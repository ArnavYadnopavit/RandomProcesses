import numpy as np
import matplotlib.pyplot as plt

def Threshold(k=30,n=70,p1=0.8,p2=0.2,T=18):
    Wealth=np.zeros(10000)
    Wealth[0]=k
    Result=np.zeros(10000)
    last=0
    while(k>5 and k<n):
        P=np.random.uniform(0,1)
        if(k>=T):
            if(P<p2):
                Result[last]=1
                k+=9
            else:
                k-=9
        else:
            if(P<p1):
                Result[last]=1
                k+=6
            else:
                k-=6
        last+=1
        Wealth[last]=k
    it=np.arange(0,10000)
    #plt.plot(it[:last+1],Wealth[:last+1],label="Threshold")
    return last,Result[last]

def Adaptive(k=30,n=70,p1=0.8,p2=0.2):
    Wealth=np.zeros(10000)
    Result=np.zeros(10000)
    Wealth[0]=k
    last=1
    while(k>5 and k<n):
        P=np.random.uniform(0,1)
        if(Result[last-1]!=0):
            if(P<p2):
                Result[last]=1
                k+=9
            else:
                k-=9
            Wealth[last]=k
        else:
            if(P<p1):
                Result[last]=1
                k+=6
            else:
                k-=6
            Wealth[last]=k
        last+=1
    it=np.arange(0,10000)
    return last-1,Result[last]
    #plt.plot(it[:last],Wealth[:last],label="Adaptive")

#Threshold()
#Adaptive()
T=np.zeros((10000,2))
A=np.zeros((10000,2))
for i in range(10000):
    T[i]=Threshold()
    A[i]=Adaptive()-np.array([[1,0]])

plt.hist(T[:,0],label="T Stop")
plt.hist(A[:,0],label="A Stop")

print("Success Threshold=",sum(T[1,:])/10000,"\nSuccess Adaptive:",sum(A[1,:])/10000)
plt.legend()
plt.show()
