"""Aufruf: python3 engine/render.py videos/NN-name test   (kontrolle.jpg, 3 Bilder je Szene)
          python3 engine/render.py videos/NN-name voll   (bild.mp4, 2 Prozesse)"""
import sys,json,subprocess,os,shutil
from playwright.sync_api import sync_playwright
V=os.path.abspath(sys.argv[1]);E=os.path.dirname(os.path.abspath(__file__));TL=json.load(open(V+'/tl.json'));N=TL['N'];m=sys.argv[2]
H=V+'/_seite.html'
def page(p):
    R='' if 'window.draw' in open(V+'/szenen.js').read() else f'<script src=file://{E}/rahmen.js></script>'
    open(H,'w').write(f"<meta charset=utf8><style>@font-face{{font-family:An;src:url(file://{E}/fonts/Anton-Regular.ttf)}}body{{margin:0;background:#000}}canvas{{display:block}}</style><canvas id=k width=1080 height=1920></canvas><script src=tl.js></script><script src=file://{E}/figuren.js></script>{R}<script src=szenen.js></script>")
    ch=next((x for x in('/usr/bin/google-chrome','/usr/bin/chromium') if os.path.exists(x)),None)
    b=p.chromium.launch(args=['--allow-file-access-from-files'],**({'executable_path':ch} if ch else {}));g=b.new_page(viewport={'width':1080,'height':1920});g.on('pageerror',lambda e:print('FEHLER',e))
    g.goto('file://'+H);g.wait_for_function('window.ok');return g
if m=='teil':
    a,e,o=int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
    with sync_playwright() as p:
        g=page(p);ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-c:v','libx264','-crf','22','-preset','veryfast','-pix_fmt','yuv420p','-video_track_timescale','30000',o],stdin=subprocess.PIPE)
        for i in range(a,e): g.evaluate(f'draw({i})');ff.stdin.write(g.screenshot(type='jpeg',quality=92))
        ff.stdin.close();sys.exit(ff.wait())
if m=='test':
    D=V+'/_test';shutil.rmtree(D,ignore_errors=True);os.makedirs(D);k=0
    with sync_playwright() as p:
        g=page(p)
        for s in TL['shots']:
            for q in(.15,.5,.92): g.evaluate(f"draw({s['a']+int((s['b']-s['a'])*q)})");g.screenshot(path=f'{D}/{k:03d}.jpg',type='jpeg',quality=85);k+=1
    subprocess.run(['ffmpeg','-v','error','-y','-i',D+'/%03d.jpg','-vf',f'scale=210:-1,tile=12x{-(-k//12)}','-frames:v','1',V+'/kontrolle.jpg'],check=True);shutil.rmtree(D)
if m=='voll':
    h=N//2;ps=[subprocess.Popen([sys.executable,__file__,V,'teil',str(a),str(b),f'{V}/_{i}.mp4']) for i,(a,b) in enumerate(((0,h),(h,N)))]
    if any([x.wait() for x in ps]): sys.exit('Rendern fehlgeschlagen')
    open(V+'/_l.txt','w').write('file _0.mp4\nfile _1.mp4\n');subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i',V+'/_l.txt','-c','copy',V+'/bild.mp4'],check=True)
    for x in('_0.mp4','_1.mp4','_l.txt'): os.remove(V+'/'+x)
if os.path.exists(H): os.remove(H)
