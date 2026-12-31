"""python3 engine/render.py videos/NN-name still 1.0 3.5 ...  -> kontrolle.jpg   |   ... teil 0|1  -> p0.mp4/p1.mp4"""
import sys,json,subprocess,os,pathlib
from playwright.sync_api import sync_playwright
V=pathlib.Path(sys.argv[1]).resolve();d=json.load(open(V/'zeiten.json'));m=sys.argv[2]
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1920});err=[];g.on('pageerror',lambda e:err.append(str(e)))
    g.goto((V/'szene.html').as_uri());g.evaluate('d=>init(d)',d);g.wait_for_timeout(600);g.evaluate('document.fonts.ready');g.evaluate('d=>init(d)',d)
    H=os.environ.get('HANDLE')
    if H:
        n=g.evaluate('''h=>{let n=0;const w=document.createTreeWalker(document.body,4),L=[];while(w.nextNode())if(w.currentNode.data.includes('@ki.tipps_tricks')&&!/SCRIPT|STYLE/.test(w.currentNode.parentNode.tagName))L.push(w.currentNode);
          for(const x of L){const s=document.createElement('span');const r=document.createRange();r.selectNodeContents(x);const o=r.getBoundingClientRect().width;s.style.whiteSpace='nowrap';s.textContent=x.data.replace('@ki.tipps_tricks',h);const hd=x.parentNode.id=='hd';if(!hd)s.style.fontSize=(100*16.4/18.6)+'%';x.replaceWith(s);n++}return n}''',H)
        assert n>0,'Kanalname nicht gefunden'
    if m=='still':
        fs=[]
        for i,t in enumerate(map(float,sys.argv[3:])):
            g.evaluate('t=>seek(t)',t);f=str(V/f'_s{i:02d}.jpg');g.screenshot(path=f,type='jpeg',quality=90);fs.append(f)
        subprocess.run(['montage',*fs,'-resize','360x','-tile','6x','-geometry','+4+4',str(V/'kontrolle.jpg')],check=True);[os.remove(f) for f in fs]
    else:
        k,n=int(sys.argv[3]),2;N=int(d['dur']*30);a,z=N*k//n,N*(k+1)//n;o=str(V/f'_tmp{k}.mp4')
        f=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p',o],stdin=subprocess.PIPE)
        for i in range(a,z):
            g.evaluate('t=>seek(t)',i/30);f.stdin.write(g.screenshot(type='jpeg',quality=92))
        f.stdin.close();assert f.wait()==0;os.rename(o,V/f'p{k}.mp4')
    assert not err,err
