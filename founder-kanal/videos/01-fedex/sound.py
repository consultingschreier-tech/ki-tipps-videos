import numpy as np,wave,json,subprocess,os,sys
os.chdir(sys.argv[1])
from scipy.signal import butter,sosfilt
sr=48000;TL=json.load(open('tl.json'));D=TL['N']/30;n=int(D*sr)
subprocess.run('ffmpeg -v error -y -i stimme.mp3 -af "atempo=1.1,highpass=f=70,loudnorm=I=-15:TP=-2:LRA=7" -ar 48000 -ac 1 stimme48.wav',shell=True,check=True)
vo=np.frombuffer(wave.open('stimme48.wav').readframes(10**9),np.int16)/32768.;V=np.zeros(n);V[:min(n,len(vo))]=vo[:n]
rng=np.random.default_rng(3);f=lambda x,lo,hi:sosfilt(butter(2,[lo,hi],'band',fs=sr,output='sos'),x)
fx=np.zeros(n);mu=np.zeros(n)
def add(b,t,s,g):
    i=int(t*sr)
    if i<n: m=min(len(s),n-i);b[i:i+m]+=s[:m]*g
tt=lambda d:np.arange(int(d*sr))/sr
def hit():t=tt(1.3);return np.sin(2*np.pi*(44*t+18*(1-np.exp(-t*18))/18*3))*np.exp(-t*4)+.35*f(rng.normal(size=len(t)),60,900)*np.exp(-t*16)
def wh(d=.42):t=tt(d);return f(rng.normal(size=len(t)),500,5000)*np.sin(np.pi*t/d)**2
def chip():
    t=tt(.09);return sum(np.sin(2*np.pi*q*t)*np.exp(-t*a) for q,a in((3100+rng.uniform(-300,300),75),(4700+rng.uniform(-400,400),95),(6900,130)))/3+.3*f(rng.normal(size=len(t)),2500,9000)*np.exp(-t*160)
def cardS():t=tt(.13);return f(rng.normal(size=len(t)),1800,8000)*np.exp(-((t-.05)/.03)**2)
S={s['n']:s['a']/30 for s in TL['shots']}

a=lambda s,d,w,g:add(fx,S[s]+d,w,g)
def thud():t=tt(.7);return np.sin(2*np.pi*np.cumsum(120*(.28)**(t/.7))/sr)*np.exp(-t*6)+.5*f(rng.normal(size=len(t)),80,1400)*np.exp(-t*20)
paper=lambda:f(rng.normal(size=int(.28*sr)),1500,9000)*np.exp(-tt(.28)*12)
flap=lambda:f(rng.normal(size=int(.03*sr)),1200,6000)*np.exp(-tt(.03)*150)
def bell(q,d=1.3):t=tt(d);return(np.sin(2*np.pi*q*t)+.5*np.sin(2*np.pi*q*2.01*t)+.2*np.sin(2*np.pi*q*3.02*t))*np.exp(-t*4.5)
def jetS(d):t=tt(d);return f(rng.normal(size=len(t)),120,1400)*np.sin(np.pi*t/d)**2
add(fx,0,hit(),.5)
for k in range(12):add(fx,.25+k*.07,chip(),.13)
a('bet',1.93,hit(),.5);a('bet',3.72,cardS(),.35);a('bet',4.07,cardS(),.35);a('bet',4.2,wh(.6),.2)
a('a1',0,hit(),.5);a('a1',.1,jetS(1.8),.25);a('a2',.25,bell(1174),.09);a('a2',.9,wh(),.15)
for k in range(10):a('a2',1.0+k*.07,chip(),.09)
a('a2',2.35,hit(),.3);a('a3',0,jetS(2.0),.45);a('a3',1.0,hit(),.5);a('a4',.3,hit(),.55)
a('b1',0,hit(),.45)
for k in range(9):a('b1',.1+k*.2,cardS(),.22)
a('b2',.2,paper(),.45);a('b2',.62,thud(),.3);a('b2',.95,paper(),.4);a('b3',.04,hit(),.5);a('b3',0,paper(),.4);a('b3',1.38,thud(),1.0)
t=tt(.7);a('b4',0,f(np.sign(np.sin(2*np.pi*np.cumsum(55+50*t)/sr)),150,900)*np.sin(np.pi*t/.7),.13);a('b4',.66,thud(),.5);a('b4',.76,hit(),.35)
a('c1',0,wh(),.12);a('c2',.2,thud(),.9);a('c2',.2,hit(),.6)
for k in range(34):a('d1',.0+k*.022,flap(),.3)
a('d1',1.12,bell(988,.6),.07);a('d1',1.25,wh(.35),.2)
t=tt(.35);a('d2',.14,f(np.sign(np.sin(2*np.pi*120*t)),100,3500)*((t<.08)|(t>.16)),.07);a('d2',0,jetS(1.5),.35)
a('flip',.5,cardS(),.5);a('flip',1.12,cardS(),.5);a('flip',1.5,hit(),.5);a('flip',1.5,bell(1568),.08)
a('e1',0,hit(),.35)
for k in range(12):a('e1',.3+k*.13,cardS(),.05)
a('e1',1.95,hit(),.6);a('e1',1.9,wh(.3),.25)
for k in range(30):a('win',k*.04,flap(),.3)
a('win',1.08,bell(1568),.1);a('win',1.1,hit(),.5)
a('f1',0,wh(),.12);a('f2',.15,wh(.3),.12);t=tt(1.0);a('f3',.15,np.sin(2*np.pi*np.cumsum(260*(.35)**t)/sr)*np.exp(-t*2),.14);a('f3',.95,thud(),.35)
for k in range(7):a('g1',.28+k*.171,bell(523*2**([0,2,4,7,9,12,14][k]/12),.5),.06)
a('g1',.78,hit(),.35);a('g2',.68,thud(),.4);a('g2',1.5,hit(),.4)
for k in range(44):a('h1',.15+k*.055,flap(),.18)
a('h1',2.3,hit(),.5);a('i1',.6,wh(.35),.3);a('i1',.88,hit(),.9);a('i1',.9,jetS(2.2),.35)
for m in(587,740,880):a('i1',.9,bell(m,2.2),.05)
# music: minor pulse, 100 bpm
b=.6;prog=[36.71*2,36.71*2,29.14*2,32.7*2]
for k in range(int(D/(b/2))):
    T=k*b/2
    if (S['c2']+.1<T<S['d1']) or (S['i1']<T<S['i1']+.85) or (S['d2']-.1<T<S['flip']+1.4 and k%4): continue
    r=(prog if T<S['g1'] else [43.65*2,49*2,36.71*2,36.71*2])[int(T/(b*8))%4];t=tt(.3);e=np.exp(-t*9)
    add(mu,T,(np.sin(2*np.pi*r*t)+.35*np.sin(4*np.pi*r*t))*e*(1-np.exp(-t*300)),.34 if k%2==0 else .2)
    if k%2:h=tt(.05);add(mu,T,f(rng.normal(size=len(h)),6000,12000)*np.exp(-h*90),.07)
for j in range(int(D/(b*8))+1):
    r=prog[j%4]*2;L=b*8+.6;t=tt(L);e=np.minimum(1,np.minimum(t/.8,(L-t)/.8));add(mu,j*b*8,sum(np.sin(2*np.pi*r*q*t*(1+d)) for q in(1,1.189207,1.498307,2) for d in(-.0015,.0015))*e,.014)
env=np.convolve(np.abs(V),np.ones(4800)/4800,'same');duck=1-.45*np.clip(env/.06,0,1)
m=V*1.0+fx*.55*(1-.2*np.clip(env/.06,0,1))+mu*.55*duck
fo=int(.5*sr);m[-fo:]*=np.linspace(1,0,fo);m=np.tanh(m*1.05)
w=wave.open('mix.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(m,-1,1)*32000).astype(np.int16).tobytes())
