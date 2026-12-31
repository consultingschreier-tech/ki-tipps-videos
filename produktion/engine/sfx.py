import numpy as np,json,wave
import sys,os
V=sys.argv[1]
d=json.load(open(V+'/zeiten.json'));T=d['T'];W=d['W'];sr=48000;N=int(d['dur']*sr);o=np.zeros(N);R=np.random.default_rng(3)
def add(x,t,g):
    i=max(0,int(t*sr));e=min(N,i+len(x));o[i:e]+=g*x[:e-i]
def pop(f=520,n=.13):
    t=np.arange(int(n*sr))/sr;return np.sin(2*np.pi*(f*t+f*.5*(1-np.exp(-t*40))/40))*np.exp(-t*34)
def whoosh(n=.5):
    m=int(n*sr);x=R.standard_normal(m);X=np.fft.rfft(x);f=np.fft.rfftfreq(m,1/sr);X*=np.exp(-((np.log2(f+1)-np.log2(900))/1.1)**2);x=np.fft.irfft(X,m);x/=abs(x).max();return x*np.sin(np.pi*np.linspace(0,1,m))**2
def thud():
    t=np.arange(int(.22*sr))/sr;return np.sin(2*np.pi*(95*t+3*(1-np.exp(-t*30))))*np.exp(-t*18)

tick=lambda:pop(1500,.03)
g=lambda i,k:W[i][k]['a']
def typ(a,b,n):
    for k in range(n):add(tick(),a+(b-a)*k/n+R.uniform(0,.02),.035)

def ring(n):
    t=np.arange(int(n*sr))/sr;e=np.minimum(1,np.minimum(t,n-t)*40);return e*(np.sin(2*np.pi*880*t)*(np.sin(2*np.pi*11*t)>0)+np.sin(2*np.pi*1108*t)*(np.sin(2*np.pi*11*t)<=0))
def frei(n=.8):
    t=np.arange(int(n*sr))/sr;return np.sin(2*np.pi*425*t)*np.minimum(1,np.minimum(t,n-t)*60)
exec(open(V+'/sfx.py').read())
w=wave.open(V+'/sfx.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(o,-1,1)*32767*.8).astype('<i2').tobytes())
