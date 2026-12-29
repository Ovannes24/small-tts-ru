import numpy as np,glob,collections
from scipy.signal import resample_poly
from scipy.fft import rfft, irfft
from scipy.ndimage import maximum_filter1d,median_filter
# 0-3.5k 125hz, then sparser
F=np.r_[125:3501:125,3750,4000,4300,4600,4900,5250,5650,6100,6600,7200,7850]
hz=np.arange(257)*31.25
W=np.maximum(0,1-abs(hz[:,None]-F)/np.maximum(151,np.gradient(F)))
W/=W.sum(0)
win=np.hanning(401);wn=(win**2).sum()**.5
acw=irfft(abs(rfft(win,n=1024))**2)[:250]/wn**2

def analyze(a):
 a=resample_poly(a,320,441)
 x=np.lib.stride_tricks.sliding_window_view(np.pad(a,200),401)[::80].astype('d')
 xx=x*win/wn
 sp=np.abs(rfft(xx,n=512))**2
 # use log power
 spec=.5*np.log2(1e-10+sp@W)
 xx=np.lib.stride_tricks.sliding_window_view(np.pad(a,320),641)[::80].astype('d')
 ac=irfft(abs(rfft(xx,n=1024))**2)[:,:250];ac/=ac[:,:1]+1e-9
 ac=ac/(1-np.arange(250)/641)**.85
 peaks=(maximum_filter1d(ac,11)==ac)&(np.arange(250)>79)&(np.arange(250)<238)
 idx=(ac*peaks*np.exp(-np.arange(250)*.0008)).argmax(1);v=ac[np.arange(len(ac)),idx]*(idx>0)
 pitch=16000/np.maximum(1,idx)
 return np.c_[spec,v,pitch]
if __name__=='__main__':
 X=[];info=[]
 for i in sorted(glob.glob('data/*.npz')):
  z=np.load(i); y=analyze(z['a']);X.append(y); info.append((str(z['s']),z['d'],len(y)))
 y=np.vstack(X);print(F,len(F),y.shape);print(y.mean(0).round(2),y.std(0).round(2));print(np.percentile(y[y[:,-2]>.5,-1],[5,25,50,75,95]),np.percentile(y[:,-2],[5,25,50,75,95]));np.save('Y.npy',y);import pickle;pickle.dump(info,open('infos','wb'))
