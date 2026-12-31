
const $=q=>document.querySelector(q),c=x=>Math.max(0,Math.min(1,x)),P=(t,a,d)=>c((t-a)/d),out=x=>1-Math.pow(1-x,4),io=x=>x<.5?8*x**4:1-Math.pow(-2*x+2,4)/2,back=x=>x<=0?0:x>=1?1:1+2.4*Math.pow(x-1,3)+1.4*Math.pow(x-1,2),mix=(a,b,p)=>a+(b-a)*p;
const W3=$('#w');
function box(w,h,r,d,face,side,html,cls=''){const o=document.createElement('div');o.className='o';const n=Math.max(1,Math.round(d/4));let s='';const rad=typeof r=='string'?r:r+'px';
 s+=`<div style="width:${w*1.5}px;height:${h*1.5}px;left:${-w*.75}px;top:${-h*.75+h*.16}px;transform:translateZ(${-d-60}px);background:radial-gradient(closest-side,#000a,#0000);opacity:.55"></div>`;
 for(let i=0;i<n;i++)s+=`<div style="width:${w}px;height:${h}px;left:${-w/2}px;top:${-h/2}px;border-radius:${rad};background:${i==0?side:side};transform:translateZ(${-d+i*4}px)"></div>`;
 s+=`<div class="f ${cls}" style="width:${w}px;height:${h}px;left:${-w/2}px;top:${-h/2}px;border-radius:${rad};background:${face};transform:translateZ(1px)">${html}</div>`;
 o.innerHTML=s;W3.appendChild(o);return o}
const put=(o,x,y,z,rx,ry,rz,s)=>{o.style.display=s>.004?'block':'none';o.style.transform=`translate3d(${x}px,${y}px,${z}px) rotateX(${rx}deg) rotateY(${ry}deg) rotateZ(${rz}deg) scale3d(${s},${s},${s})`};
const hl='<div style="position:absolute;inset:0;background:linear-gradient(160deg,#ffffff40,#fff0 45%)"></div>';

const el=(o,q)=>o.querySelector(q);
const bot=box(420,310,'84px 84px 20px 84px',72,'linear-gradient(160deg,#3B86FF,#1F6FEB)','#0F438F',`${hl}<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;gap:26px;color:#fff;font-weight:900;font-size:210px;letter-spacing:-.05em"><span>KI</span><i id=cu style="width:22px;height:170px;background:#FF7A3D;border-radius:8px"></i></div>`);
const FC={w:['#fff','#8EA6C2','#1F6FEB'],o:['linear-gradient(160deg,#FF9A66,#FF7A3D)','#B84A18','#1B0D05'],b:['linear-gradient(160deg,#3B86FF,#1F6FEB)','#0F438F','#fff'],r:['linear-gradient(160deg,#F0594A,#D93A2B)','#8E1F14','#fff'],g:['linear-gradient(160deg,#4FD08A,#1FA563)','#0D6138','#fff'],n:['#1B2E5C','#0A1430','#fff'],y:['linear-gradient(160deg,#FFD27A,#FFB02E)','#A86A08','#4A2C00']};
const tile=(txt,k,w=180,h=180,fs=124,r=48,d=44)=>box(w,h,r,d,FC[k][0],FC[k][1],`${hl}<div style="position:relative;height:${h}px;display:flex;align-items:center;justify-content:center;text-align:center;font-weight:900;font-size:${fs}px;line-height:1.05;letter-spacing:-.03em;color:${FC[k][2]}">${txt}</div>`);
const CH='<svg width="120" height="120" viewBox="0 0 180 180"><path d="M40 94L76 128L142 54" fill="none" stroke="#fff" stroke-width="28" stroke-linecap="round" stroke-linejoin="round"/></svg>';
const cur='<i style="display:inline-block;width:8px;height:.86em;background:#FF7A3D;vertical-align:-.1em;margin-left:6px"></i>';
const BM=()=>box(150,210,'26px 26px 0 0',36,'#FF7A3D','#B84A18','<div style="position:absolute;left:0;bottom:-1px;width:0;height:0;border:75px solid transparent;border-bottom:62px solid #10233A;border-top:0"></div>');
let D,T,W,G=[];const g=(i,k)=>W[i][k].a;
function caps(C){G=[];$('#cap').innerHTML='';C.forEach(q=>{let k=q[2]||0,h='';const ws=[];q[1].forEach(l=>{h+='<div class=l>';l.split(' ').forEach(cl=>{const w=W[q[0]][k++];if(!w)throw 'Wort fehlt '+q[0];ws.push(w);h+=`<span class="${cl.replace(/\+/g,' ')}">${w.x.replace(/[„“]/g,'')}${cl.includes('U')?'<u></u>':''}</span>`});h+='</div>'});
 const e=document.createElement('div');e.innerHTML=h;e.style.cssText='position:absolute;display:flex;flex-direction:column;align-items:center';$('#cap').appendChild(e);[...e.querySelectorAll('.l')].forEach(l=>{if(l.offsetWidth>960)l.style.zoom=960/l.offsetWidth});G.push({e,ws,a:ws[0].a,sp:[...e.querySelectorAll('span')]})});
 G.forEach((x,i)=>{x.z=Math.min(x.ws[x.ws.length-1].b+.55,G[i+1]?G[i+1].a-.2:99)})}
let sw=0;
function frame(t,L){let lt=false,clip='circle(0px at 50% 1010px)';L.forEach(([a,b])=>{const p=out(P(t,a-.15,.55)),e=io(P(t,b-.32,.5));if(t>a-.2&&t<b+.25){clip=e>0?`circle(${1300*(1-e)}px at 50% 1010px)`:`circle(${1500*p}px at 50% 1010px)`;lt=p>.35&&e<.55}});$('#light').style.clipPath=clip;
 document.body.style.color=lt?'#10233A':'#fff';document.body.style.setProperty('--o',lt?'#D9480F':'#FF8A50');
 const x=$('#cv').getContext('2d');x.clearRect(0,0,1080,1920);x.fillStyle=lt?'#1F6FEB':'#9CC4FF';for(let i=0;i<70;i++){const a=i*2.399,r=120+(i*37%560),s=.05+(i%5)*.014;x.globalAlpha=(.18+.3*Math.abs(Math.sin(t*1.3+i)))*(1-r/900);x.beginPath();x.arc(540+Math.cos(a+t*s)*r,1010+Math.sin(a+t*s)*r*1.15,2+(i%3),0,7);x.fill()}
 sw=Math.sin(t*1.1);W3.style.transform=`rotateX(${4+Math.cos(t*.9)*2}deg) rotateY(${sw*6}deg)`;$('#cu').style.opacity=(t*1.8%1)<.6?1:.15;
 G.forEach(q=>{const f=q===G[0],on=(f||t>=q.a-.1)&&t<q.z+.12;q.e.style.display=on?'flex':'none';if(!on)return;const x=P(t,q.z,.12);q.e.style.opacity=1-x;q.e.style.filter=x>0?`blur(${x*18}px)`:'none';q.e.style.transform=`translateY(${-x*20}px)`;
  q.sp.forEach((s,i)=>{const w=q.ws[i],p=f?1:out(P(t,w.a-.08,.26)),cu=t<w.b+.12||i==q.ws.length-1||/\bb\b|or/.test(s.className);s.style.opacity=p*(cu?1:.72);s.style.filter=p<1?`blur(${(1-p)*14}px)`:'none';s.style.transform=`translateY(${(1-p)*16}px)`;const u=s.querySelector('u');if(u)u.style.width=out(P(t,w.a+.1,.35))*100+'%'})})}
