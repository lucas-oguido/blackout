const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
const mk=async(w,h)=>{const c=await b.newContext({viewport:{width:w,height:h},hasTouch:true,isMobile:true,deviceScaleFactor:2});const p=await c.newPage();p.errs=[];p.on('pageerror',e=>p.errs.push(e.message));await p.goto('file:///home/claude/v50/' + require('path').basename(process.argv[2]) + '');await p.waitForTimeout(700);return p};
// 1) em pé: aviso de girar
let p=await mk(390,780);await p.screenshot({path:'l55_retrato.png'});console.log('retrato rotate visível:',await p.evaluate(()=>getComputedStyle(document.getElementById('rotate')).display));
// 2) deitado: título
p=await mk(844,390);await p.screenshot({path:'l55_titulo.png'});
console.log('título: rolagem?',await p.evaluate(()=>{const s=document.getElementById('mStart');return [s.scrollHeight,s.clientHeight]}));
await p.click('#skipIntroBtn');await p.waitForTimeout(700);
for(let i=0;i<120;i++){const st=await p.evaluate(()=>({d:S.dialogue,c:!!S.dchoice,m:S.modal,p:S.dpause,sc:S.scripted}));if(!st.d&&!['info','study','lore'].includes(st.m))break;if(st.p){await p.waitForTimeout(300);continue}await p.keyboard.press(st.c?'1':'Enter');await p.waitForTimeout(120)}
await p.waitForTimeout(500);
console.log('modo:',await p.evaluate(()=>[S.mode,S.dialogue,S.modal,S.scripted,document.body.className]));
await p.screenshot({path:'l55_jogo.png'});
// 3) analógico: arrasta o joystick com eventos de ponteiro
const move=async(fx,fy,ms)=>{await p.evaluate(([fx,fy])=>{const el=document.getElementById('joy'),r=el.getBoundingClientRect();const cx=r.left+r.width/2,cy=r.top+r.height/2;const o={pointerId:7,bubbles:true,pointerType:'touch',isPrimary:true};el.dispatchEvent(new PointerEvent('pointerdown',{...o,clientX:cx,clientY:cy}));el.dispatchEvent(new PointerEvent('pointermove',{...o,clientX:cx+fx*r.width/2,clientY:cy+fy*r.height/2}))},[fx,fy]);await p.waitForTimeout(ms)};
const rel=async()=>{await p.evaluate(()=>{const el=document.getElementById('joy');el.dispatchEvent(new PointerEvent('pointerup',{pointerId:7,bubbles:true,pointerType:'touch'}))})};
await p.evaluate(()=>{p.x=480;p.y=420});const a=await p.evaluate(()=>[p.x,p.y]);
await move(.45,0,600);const b1=await p.evaluate(()=>[p.x,p.y,p.f,joy.m.toFixed(2)]);await rel();await p.waitForTimeout(100);
await p.evaluate(()=>{p.x=480;p.y=420});await move(1,0,600);const b2=await p.evaluate(()=>[p.x,p.y,p.f,joy.m.toFixed(2)]);await p.screenshot({path:'l55_joy.png'});await rel();
console.log('início',a,'| meio (45%):',b1,'| cheio:',b2,'| solto:',await p.evaluate(()=>[joy.m,document.getElementById('knob').style.transform]));
await p.evaluate(()=>{p.x=480;p.y=420});await move(0,-1,400);console.log('cima:',await p.evaluate(()=>[Math.round(p.y),p.f]));await rel();
console.log('erros:',p.errs.join('|')||'nenhum');await b.close()})();
