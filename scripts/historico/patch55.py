# v54 -> v55: celular na horizontal + analógico virtual no lugar das setas.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def R(old,new,count=1):
    global s
    n=s.count(old); assert n==count,(n,old[:90])
    s=s.replace(old,new)

# ---- 1. HTML: controles (analógico + E), aviso de girar o celular, botões da tela inicial agrupados
R('''<div id="touch"><div class="dpad"><button data-k="ArrowUp">▲</button><button data-k="ArrowLeft">◀</button><button data-k="ArrowDown">▼</button><button data-k="ArrowRight">▶</button></div><div class="tbtn"><button data-k="e">E<small>interagir</small></button><button data-k="Enter">⏎<small>avançar</small></button></div></div>''',
'''<div id="touch"><div id="joy"><div id="knob"></div></div><div class="tbtn"><button data-k="e">E<small>interagir</small></button></div></div>
<div id="rotate"><div class="ph">📱</div><b>GIRE O CELULAR</b><span>O BLACKOUT é jogado na horizontal</span></div>''')
R(''' <button id="startBtn">INICIAR</button> <button id="skipIntroBtn" class="secondary" style="display:none;font-size:11px;padding:10px 14px">PULAR ABERTURA</button> <button id="skipFinalBtn" class="secondary" style="display:none;font-size:11px;padding:10px 14px">VER O OUTRO FINAL</button>''',
''' <div class="startbtns"><button id="startBtn">INICIAR</button> <button id="skipIntroBtn" class="secondary" style="display:none;font-size:11px;padding:10px 14px">PULAR ABERTURA</button> <button id="skipFinalBtn" class="secondary" style="display:none;font-size:11px;padding:10px 14px">VER O OUTRO FINAL</button></div>''')

# ---- 2. CSS
R('@media(max-width:700px){body{padding:6px}','@media(max-width:700px),(max-height:520px) and (orientation:landscape){body{padding:6px}')
R('</style></head>','''/* ---- celular: modo horizontal + analógico ---- */
#joy,#rotate{display:none}
body.touch #touch{display:block;margin:0}
body.touch #joy{display:block;position:fixed;left:max(14px,env(safe-area-inset-left));bottom:14px;width:116px;height:116px;border-radius:50%;background:#32185a66;border:2px solid #a97be0aa;touch-action:none;z-index:40}
#knob{position:absolute;left:50%;top:50%;width:50px;height:50px;margin:-25px 0 0 -25px;border-radius:50%;background:#ff3fa4d0;border:2px solid #ffd0ec;box-shadow:0 0 12px #ff3fa488;pointer-events:none}
body.touch .tbtn{position:fixed;right:max(18px,env(safe-area-inset-right));bottom:22px;z-index:40}
body.touch .tbtn button{width:74px;height:74px;border-radius:50%;background:#32185acc;font-size:24px}
body.touch.busy #touch,body.touch.inmodal .vol{display:none}
#rotate{position:fixed;inset:0;z-index:100;background:#0b0418;color:var(--ink);flex-direction:column;align-items:center;justify-content:center;gap:14px;text-align:center;padding:24px;font-size:12px;line-height:1.8;letter-spacing:.08em}
#rotate b{font-family:var(--disp);font-size:15px;color:var(--acc);letter-spacing:.14em}
#rotate .ph{font-size:64px;animation:rotph 2.2s ease-in-out infinite}
@keyframes rotph{0%,25%{transform:rotate(0)}60%,100%{transform:rotate(-90deg)}}
@media(orientation:portrait) and (max-width:700px){body.touch #rotate{display:flex}}
@media(orientation:landscape){
 body.touch{padding:0;height:100vh;height:100dvh;overflow:hidden}
 body.touch .game{width:min(100vw,calc(100vh*16/9));width:min(100vw,calc(100dvh*16/9))}
 body.touch .frame{border-width:0;border-radius:0}
 body.touch footer{display:none}
 body.touch header{height:0;margin:0;overflow:visible}
 body.touch header>:not(.vol){display:none}
 body.touch .vol{position:fixed;top:48px;right:8px;z-index:45}
 body.touch .vol input,body.touch .vol #volPct{display:none}
 body.touch .vol button{padding:6px 9px;font-size:15px}
}
/* tela inicial em duas colunas quando a janela é baixa (celular deitado) */
.startbtns{margin-top:4px}
@media(max-height:520px) and (orientation:landscape){
 .screen{padding:8px}
 #mStart .box{max-width:none;width:100%;display:grid;grid-template-columns:1fr 1fr;column-gap:20px;align-items:center}
 #mStart .box>h1,#mStart .box>h4,#mStart .box>p,#mStart .box>.startbtns{grid-column:1/-1}
 #mStart h1{margin:0}#mStart h4{margin:2px 0 4px}#mStart p{margin:2px 0}
 #mStart .gsel{margin:4px 0}#mStart input:not([type=checkbox]){margin:2px 0 4px;padding:7px}
 #mStart .a11y{margin:0}
 /* janelas (questões, material, senha) mais compactas */
 .modal{padding:6px}.card{padding:9px 14px}.card h2{font-size:12px;margin:0 0 4px}.card h3{margin:8px 0 2px}.card p{font-size:12px;line-height:1.45;margin:4px 0}.card ul{line-height:1.45}
 .qmeta{font-size:9px;margin-bottom:4px}.opts{grid-template-columns:1fr 1fr;gap:6px;margin:6px 0}.opt{padding:7px 9px;font-size:12px}
 .fb{font-size:11px;line-height:1.45;margin-top:4px}.actions button{padding:8px 14px;font-size:11px}.card hr{margin:8px 0}
}
</style></head>''')

# ---- 3. JS: estado do analógico e movimento proporcional
R('const keys={};','const keys={};\nconst joy={x:0,y:0,m:0};   // analógico virtual (celular): x,y de -1 a 1; m = intensidade 0..1')
R('''  if(keys.a||keys.ArrowLeft)dx--;if(keys.d||keys.ArrowRight)dx++;if(keys.w||keys.ArrowUp)dy--;if(keys.s||keys.ArrowDown)dy++;
  p.moving=!!(dx||dy);
  if(dx||dy){const n=Math.hypot(dx,dy),sp=CFG.SPEED*dt*60,was=hits(p.x,p.y);''',
'''  if(keys.a||keys.ArrowLeft)dx--;if(keys.d||keys.ArrowRight)dx++;if(keys.w||keys.ArrowUp)dy--;if(keys.s||keys.ArrowDown)dy++;
  let amp=1;   // teclado: velocidade cheia; analógico: proporcional à inclinação (zona morta de 18 %)
  if(!dx&&!dy&&joy.m>.18){dx=joy.x;dy=joy.y;amp=Math.min(1,.35+joy.m*.75)}
  p.moving=!!(dx||dy);
  if(dx||dy){const n=Math.hypot(dx,dy),sp=CFG.SPEED*dt*60*amp,was=hits(p.x,p.y);''')
R("p.f=dx?(dx>0?'r':'l'):(dy>0?'d':'u');S.stepT","p.f=(Math.abs(dx)>=Math.abs(dy)&&dx)?(dx>0?'r':'l'):(dy>0?'d':'u');S.stepT")

# ---- 4. JS: analógico, esconder controles quando há diálogo/janela, tela cheia + horizontal
R('''document.querySelectorAll('#touch button').forEach(b=>{
 const k=b.dataset.k,hold=k.startsWith('Arrow');''','''(function(){   // analógico virtual: arrasta o botão; solta e ele volta ao centro
 const el=$('joy'),kn=$('knob');let id=null;
 const set=e=>{const r=el.getBoundingClientRect(),max=r.width/2-8;let dx=e.clientX-(r.left+r.width/2),dy=e.clientY-(r.top+r.height/2);const d=Math.hypot(dx,dy),k=d>max?max/d:1;dx*=k;dy*=k;
  kn.style.transform='translate('+dx+'px,'+dy+'px)';joy.x=dx/max;joy.y=dy/max;joy.m=Math.min(1,Math.hypot(joy.x,joy.y))};
 const end=()=>{id=null;kn.style.transform='';joy.x=joy.y=joy.m=0};joy.reset=end;
 el.addEventListener('pointerdown',e=>{e.preventDefault();id=e.pointerId;try{el.setPointerCapture(id)}catch(_){}set(e)});
 el.addEventListener('pointermove',e=>{if(e.pointerId===id){e.preventDefault();set(e)}});
 ['pointerup','pointercancel','lostpointercapture'].forEach(t=>el.addEventListener(t,e=>{if(e.pointerId===id)end()}));
 el.addEventListener('contextmenu',e=>e.preventDefault());
})();
// os controles somem durante diálogos, janelas e cenas (aí valem os botões da própria tela)
setInterval(()=>{const busy=S.mode!=='play'||!!(S.dialogue||S.modal||S.scripted||S.fading);document.body.classList.toggle('busy',busy);document.body.classList.toggle('inmodal',!!S.modal);if(busy&&joy.m)joy.reset()},120);
// ao iniciar no celular: tela cheia + trava na horizontal (funciona no Android/Chrome; no iPhone basta girar o aparelho)
const goLandscape=()=>{if(!document.body.classList.contains('touch'))return;try{const d=document.documentElement;(d.requestFullscreen?d.requestFullscreen():Promise.reject()).then(()=>screen.orientation&&screen.orientation.lock&&screen.orientation.lock('landscape')).catch(()=>{})}catch(_){}};
['startBtn','skipIntroBtn','skipFinalBtn'].forEach(i=>$(i).addEventListener('click',goLandscape));
document.querySelectorAll('#touch button').forEach(b=>{
 const k=b.dataset.k,hold=k.startsWith('Arrow');''')
s=s.replace('(v54)','(v55)')
open(dst,'w',encoding='utf-8').write(s)
