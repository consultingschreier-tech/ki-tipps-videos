"""Klangbausteine + Musikbett. In sound.py: from klang import *; S,a,fertig=start(); a('szene',sek,klang(),laut); fertig(dur_ab='szene',stumm=[(von,bis)])"""
import numpy as np,wave,json,subprocess
from scipy.signal import butter,sosfilt
sr=48000;rng=np.random.default_rng(3)
f=lambda x,lo,hi:sosfilt(butter(2,[lo,hi],'band',fs=sr,output='sos'),x)
tt=lambda d:np.arange(int(d*sr))/sr;ns=lambda d:rng.normal(size=int(d*sr))
def hit():t=tt(1.3);return np.sin(2*np.pi*(44*t+3*(1-np.exp(-t*18))))*np.exp(-t*4)+.35*f(ns(1.3),60,900)*np.exp(-t*16)
def wh(d=.42):t=tt(d);return f(ns(d),500,5000)*np.sin(np.pi*t/d)**2
def thud():t=tt(.7);return np.sin(2*np.pi*np.cumsum(120*(.28)**(t/.7))/sr)*np.exp(-t*6)+.5*f(ns(.7),80,1400)*np.exp(-t*20)
def chip():
    t=tt(.09);return sum(np.sin(2*np.pi*q*t)*np.exp(-t*a) for q,a in((3100+rng.uniform(-300,300),75),(4700,95),(6900,130)))/3+.3*f(ns(.09),2500,9000)*np.exp(-t*160)
cardS=lambda:f(ns(.13),1800,8000)*np.exp(-((tt(.13)-.05)/.03)**2)
paper=lambda:f(ns(.28),1500,9000)*np.exp(-tt(.28)*12)
flap=lambda:f(ns(.03),1200,6000)*np.exp(-tt(.03)*150)
def bell(q,d=1.3):t=tt(d);return(np.sin(2*np.pi*q*t)+.5*np.sin(4.02*np.pi*q*t)+.2*np.sin(6.04*np.pi*q*t))*np.exp(-t*4.5)
def rain(d):t=tt(d);return f(ns(d),900,7000)*np.minimum(1,np.minimum(t/.3,(d-t)/.3))
def brutzeln(d):t=tt(d);return f(ns(d),2500,11000)*(.5+.5*np.abs(f(ns(d),3,25))*6).clip(0,1.6)*np.minimum(1,np.minimum(t/.1,(d-t)/.25))
def giessen(d):t=tt(d);return(f(ns(d),300,2600)*.7+f(ns(d),2500,7000)*.3)*(1+.4*np.sin(2*np.pi*11*t))*np.minimum(1,np.minimum(t/.08,(d-t)/.12))
def hammer():t=tt(.14);return f(ns(.14),300,3000)*np.exp(-t*50)+.5*np.sin(2*np.pi*410*t)*np.exp(-t*45)
def knarz(d=.7):t=tt(d);return f(np.sign(np.sin(2*np.pi*np.cumsum(55+50*t)/sr)),150,900)*np.sin(np.pi*t/d)
def menge(d):t=tt(d);return f(ns(d),300,1800)*(.7+.3*np.sin(2*np.pi*1.3*t))*np.minimum(1,np.minimum(t/.3,(d-t)/.3))
def start(tempo=1.1):
    subprocess.run(f'ffmpeg -v error -y -i stimme.mp3 -af "atempo={tempo},highpass=f=70,loudnorm=I=-15:TP=-2:LRA=7" -ar 48000 -ac 1 stimme48.wav',shell=True,check=True)
    TL=json.load(open('tl.json'));D=TL['N']/30;n=int(D*sr);S={s['n']:s['a']/30 for s in TL['shots']}
    vo=np.frombuffer(wave.open('stimme48.wav').readframes(10**9),np.int16)/32768.;V=np.zeros(n);V[:min(n,len(vo))]=vo[:n];fx=np.zeros(n);mu=np.zeros(n)
    def add(b,t,s,g):
        i=int(max(0,t)*sr)
        if i<n:m=min(len(s),n-i);b[i:i+m]+=s[:m]*g
    def fertig(dur_ab,stumm=[]):
        b=.6;mo=[36.71*2,36.71*2,29.14*2,32.7*2];ma=[43.65*2,49*2,36.71*2,36.71*2];k=0
        while k*b/2<D:
            T=k*b/2;k+=1
            if any(x<=T<y for x,y in stumm):continue
            r=(ma if T>S[dur_ab] else mo)[int(T/(b*8))%4];t=tt(.3)
            add(mu,T,(np.sin(2*np.pi*r*t)+.35*np.sin(4*np.pi*r*t))*np.exp(-t*9)*(1-np.exp(-t*300)),.34 if k%2 else .2)
            if not k%2:add(mu,T,f(ns(.05),6000,12000)*np.exp(-tt(.05)*90),.07)
        for j in range(int(D/(b*8))+1):
            T=j*b*8;r=(ma if T>S[dur_ab] else mo)[j%4]*2;L=b*8+.6;t=tt(L);e=np.minimum(1,np.minimum(t/.8,(L-t)/.8));q3=1.259921 if T>S[dur_ab] and j%4<3 else 1.189207
            add(mu,T,sum(np.sin(2*np.pi*r*q*t*(1+d)) for q in(1,q3,1.498307,2) for d in(-.0015,.0015))*e,.014)
        env=np.convolve(np.abs(V),np.ones(4800)/4800,'same');q=np.clip(env/.06,0,1)
        m=V+fx*.55*(1-.2*q)+mu*.55*(1-.45*q);fo=int(.5*sr);m[-fo:]*=np.linspace(1,0,fo);m=np.tanh(m*1.05)
        w=wave.open('mix.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(m,-1,1)*32000).astype(np.int16).tobytes())
    return S,(lambda s,d,w,g:add(fx,S[s]+d,w,g)),fertig
