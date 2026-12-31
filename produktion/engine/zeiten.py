"""python3 engine/zeiten.py videos/NN-name  liest stimme.mp3 + text.json (Liste von Saetzen), schreibt zeiten.json"""
import numpy as np,json,re,difflib,subprocess,sys
from faster_whisper import WhisperModel
V=sys.argv[1];TXT=json.load(open(V+'/text.json'))
num={'eins':'1','zwei':'2','drei':'3','vier':'4','fünf':'5','sechs':'6','sieben':'7','acht':'8','neun':'9','zehn':'10','erstens':'1','zweitens':'2','drittens':'3','viertens':'4','fünftens':'5','11labs':'elevenlabs'}
def n(x):
    y=re.sub(r'\W','',x.lower());return num.get(y,y)
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',V+'/stimme.mp3','-ar','16000','-ac','1','-f','f32le','-'],capture_output=True).stdout,'<f4').copy();L=len(a)/16000
R=[]
for s in WhisperModel('small',compute_type='int8').transcribe(a,language='de',word_timestamps=True)[0]:
    print(f'{s.start:.2f} {s.end:.2f} {s.text}');R+=[(w.word,w.start,w.end) for w in s.words]
F=[(i,w) for i,s in enumerate(TXT) for w in s.split(' ')];tm=[None]*len(F)
for x in difflib.SequenceMatcher(None,[n(w) for _,w in F],[n(r[0]) for r in R],autojunk=False).get_matching_blocks():
    for k in range(x.size):tm[x.a+k]=[R[x.b+k][1],R[x.b+k][2]]
print('nicht erkannt (interpoliert):',[F[i][1] for i,t in enumerate(tm) if not t]);i=0
while i<len(tm):
    if tm[i]:i+=1;continue
    j=i
    while j<len(tm) and not tm[j]:j+=1
    s=tm[i-1][1] if i else 0;e=tm[j][0] if j<len(tm) else L
    for k in range(i,j):tm[k]=[s+(e-s)*(k-i)/(j-i),s+(e-s)*(k-i+1)/(j-i)]
    i=j
W=[[] for _ in TXT]
for (i,w),t in zip(F,tm):W[i].append({'x':w,'a':float(t[0]),'b':float(t[1])})
for s in W:
    for p,q in zip(s,s[1:]):p['b']=q['a']
    s[-1]['b']=min(s[-1]['b'],s[-1]['a']+1.0)
T=[[s[0]['a'],s[-1]['b']] for s in W];d=round(max(L,T[-1][1])+.9,2)
h=16000//30;env=[float(np.sqrt(np.mean(a[int(i*16000/30):int(i*16000/30)+h]**2))) if int(i*16000/30)<len(a) else 0. for i in range(int(d*30)+1)]
m=np.percentile(env,97) or 1;env=[round(min(1,x/m),3) for x in env]
json.dump({'T':T,'W':W,'dur':d,'env':env},open(V+'/zeiten.json','w'),ensure_ascii=False);print('Dauer',d)
for i,(t,s) in enumerate(zip(T,TXT)):print(i,round(t[0],2),round(t[1],2),s)
