import numpy as np,pickle,time
from phones import *
from numba import njit
np.random.seed(123)
info=pickle.load(open('infos','rb')); y=np.load('Y.npy');k=0
N=len(P);H=56;U=48
mean=np.round(y[:,:39].mean(0),2)
Y=np.c_[(y[:,:39]-mean)*.5,(y[:,39]-.5)*5].astype('f')
Y=np.clip(Y,-3,3)
# time warping: assign frames to phonemes, vary duration independently per phone
@njit
def warp(target,pred,bnd,dur):
 m=len(bnd)-1;n=len(target);q=len(pred[0]);cost=np.full((m+1,n+1),1e9);back=np.zeros((m+1,n+1),np.int32);cost[0,0]=0
 for i in range(m):
  base=bnd[i+1]-bnd[i]; ideal=dur[i];
  lo=max(3,round(ideal*.35));hi=min(48,round(ideal*2.15+3))
  l=max(0,bnd[i]-12);r=min(n,bnd[i+1]+12)
  dist=np.empty((r-l,q))
  for j in range(l,r):
   for h in range(q):
    s=0.
    for a in range(40):
     delta=target[j,a]-pred[i,h,a];s+=min(3.,delta*delta)*(3 if a==39 else 1)
    dist[j-l,h]=s/40
  for e in range(max(l+lo,bnd[i+1]-12),r+1):
   ap=.011*(e-bnd[i+1])**2
   for a in range(max(l,e-hi),min(e-lo,bnd[i]+12)+1):
    dn=e-a
    v=cost[i,a]+ap+.017*(dn-ideal)**2+.005*(dn-base)**2
    if v>=cost[i+1,e]: continue
    for j in range(dn):v+=dist[a+j-l,((2*j+1)*q)//(2*dn)]
    if v<cost[i+1,e]:cost[i+1,e]=v;back[i+1,e]=a
 out=bnd.copy();
 if cost[m,n]<1e8:
  for i in range(m,0,-1):out[i-1]=back[i,out[i]]
 return out

def data(c,st,b):
 p=np.array([P.index(a) for a in c]);l=np.r_[0,p[:-1]];r=np.r_[p[1:],0];idx=np.arange(len(c));a=np.array(st)
 return np.c_[p,l,r,a,np.r_[0,a[:-1]],np.r_[a[1:],0],np.maximum(0,1-idx/4),np.maximum(0,1-idx[::-1]/5),idx/len(c)-.5,np.ones(len(c))].astype('f')
X=[];bounds=[];units=[];counts=[];offsets=[]
for i,(s,d,n) in enumerate(info):
 c,m,st=phones(s,d);m=np.array(m)*256/110.25
 b=np.r_[0,np.rint((m[:-1]+m[1:])*.5),n].astype(int)
 X.append(data(c,st,b));bounds.append(b);units.append(c);counts.append(len(c));offsets.append(k);k+=n
X=np.vstack(X);base=np.concatenate([np.diff(b) for b in bounds]);print(X.shape,N,base.mean(),base.min(),flush=True)

def design(x,t=None,d=None):
 p,l,r=x[:,:3].T.astype(int);i=np.arange(len(x));
 if t is None:
  a=np.zeros((len(x),3*N+7),'f');a[i,p]=1;a[i,l+N]=.52;a[i,r+2*N]=.52;a[:,3*N:]=x[:,3:]*[1,.4,.4,.5,.5,.6,.35];return a
 a=np.zeros((len(x),4*N+9),'f');a[i,p]=1;a[i,p+N]=t;a[i,l+N*2]=.35*(1-t)**1.5;a[i,r+N*3]=.35*(1+t)**1.5
 a[:,4*N:4*N+7]=x[:,3:]*[.6,.23,.23,.4,.4,.15,.3];a[:,-2]=.55*(t*t-.33);a[:,-1]=.45*np.log2(d/13);return a
class Net:
 def __init__(self,layers):
  self.w=[(np.random.randn(i,j)*(.15 if k==0 else .7/i**.5)).astype('f') for k,(i,j) in enumerate(zip(layers,layers[1:]))];self.m=[w*0 for w in self.w];self.v=[w*0 for w in self.w];self.i=0
 def forward(self,x):
  self.a=[]
  for i,w in enumerate(self.w):
   self.a.append(x);x=x@w
   if i<len(self.w)-1:x=np.tanh(x)
  return x
 def train(self,x,y,steps,lr,wt=None):
  loss=0
  for j in range(steps):
   z=np.random.randint(len(x),size=384);self.i+=1
   g=self.forward(x[z])-y[z];loss+=np.mean(g*g)
   if wt is not None:g*=wt[z]
   else:
    g[:,-1]*=2.2
    g[:,:39]-=g[:,:39].mean(axis=1,keepdims=True)*.63
   for i in range(len(self.w)-1,-1,-1):
    a=self.a[i];w=self.w[i];dw=(a.T@g)/len(z)+.00016*w
    if i:g=(g@w.T)*(1-a*a)
    self.m[i]=.9*self.m[i]+.1*dw;self.v[i]=.993*self.v[i]+.007*dw**2
    w-=lr*self.m[i]/(np.sqrt(self.v[i])+1e-6)
  return round(float(loss/steps),4)
net=Net([4*N+9,H,U,40]);dur=Net([3*N+7,15,2]);dx=design(X);print(sum(w.size for w in net.w+dur.w));start=time.time();bnds=bounds
for epoch in range(6):
 d=np.concatenate([np.diff(b) for b in bnds]);b=np.r_[0,d.cumsum()[:-1]];ii=np.repeat(np.arange(len(X)),d);t=((np.arange(k)-b[ii]+.5)/d[ii])*2-1
 ok=(y[:,39]>.53)*(y[:,40]>76)*(y[:,40]<186);pit=np.bincount(ii,weights=ok*(y[:,40]-119))/np.maximum(1,np.bincount(ii,weights=ok));dy=np.c_[np.log2(d/13),pit/30].astype('f');wt=np.c_[np.ones(len(d)),np.bincount(ii,weights=ok)/d*.22].astype('f')
 print('dur',dur.train(dx,dy,600,.008 if epoch<4 else .002,wt));dp=13*2**dur.forward(dx)[:,0];
 x=design(X[ii],t,d[ii]);print('ac',epoch,net.train(x,Y,[2100,1800,1800,1800,2200,2400][epoch],[.008,.006,.005,.004,.003,.0015][epoch]),time.time()-start,flush=True)
 np.savez('model.npz',*net.w,*dur.w,mean=mean)
 if epoch==5:break
 q=11;ids=np.repeat(np.arange(len(X)),q);xx=design(X[ids],np.tile((np.arange(q)+.5)*2/q-1,len(X)),d[ids]);est=net.forward(xx).reshape(-1,q,40);del xx
 bnds=[];h=0
 for j,b0 in enumerate(bounds):
  n=counts[j];k0=offsets[j];bnds.append(warp(Y[k0:k0+b0[-1]],est[h:h+n],b0,dp[h:h+n].astype('d')));h+=n
 print('moved',np.mean(abs(np.concatenate(bnds)-np.concatenate(bounds))),flush=True)
print('sizes',[(w.shape,round(float(w.std()),3),round(float(abs(w).max()),3)) for w in net.w+dur.w]);
