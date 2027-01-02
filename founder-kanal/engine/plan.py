"""plan.json + woerter.json -> tl.json/tl.js.  Aufruf: python3 engine/plan.py videos/NN-name
plan.json: tempo, ende, szenen [[name, start in Sekunden der Original-Aufnahme]], untertitel (| = Umbruch, *wort* = gold)"""
import sys,os,json,re
os.chdir(sys.argv[1]);p=json.load(open('plan.json'));K=p['tempo'];S=p['szenen'];F=lambda t:round(t/K*30)
shots=[dict(n=s[0],a=F(s[1]),b=F(S[i+1][1] if i+1<len(S) else p['ende'])) for i,s in enumerate(S)]
o=[]
for a,b,x in json.load(open('woerter.json')):
    if x.startswith(',000'): o[-1][2]+=x
    else: o.append([a,b,x])
n=lambda s:re.sub(r"[^A-Z0-9$,']",'',s.upper()).strip(',')
c=[];i=0;bad=0
for t in p['untertitel']:
    a=o[i][0]
    for q in re.split(r'[\s|]+',t):
        if n(q)!=n(o[i][2]): print('PASST NICHT:',t,'|',q,'<>',o[i]);bad=1
        i+=1
    c.append([p.get('korrektur',{}).get(t,a)/K,0,t])
for j in range(len(c)): c[j][1]=c[j+1][0] if j+1<len(c) else 99
if i!=len(o): print('Worte uebrig:',len(o)-i);bad=1
tl=dict(shots=shots,caps=c,N=shots[-1]['b']);json.dump(tl,open('tl.json','w'));open('tl.js','w').write('window.TL='+json.dumps(tl))
print('ok' if not bad else 'PRUEFEN',tl['N'],'Bilder')
