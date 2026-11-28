const {chromium}=require('playwright');const path=require('path');
(async()=>{
 const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
 const pg=await b.newPage({viewport:{width:1140,height:760}});
 const errs=[];pg.on('pageerror',e=>errs.push(e.message));pg.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
 await pg.goto('file://'+path.resolve(process.argv[2]));await pg.waitForTimeout(400);
 const ev=(f,a)=>pg.evaluate(f,a);const sh=n=>pg.screenshot({path:'play/'+n+'.png'});require('fs').mkdirSync('play',{recursive:true});
 const flush=async()=>{for(let i=0;i<80;i++){const st=await ev(()=>({d:S.dialogue,c:!!S.dchoice,m:S.modal,p:S.dpause}));if(!st.d&&!['info','study','lore'].includes(st.m))break;if(st.p){await pg.waitForTimeout(300);continue}await pg.keyboard.press(st.c?'1':'Enter');await pg.waitForTimeout(120)}};
 await pg.evaluate(()=>document.getElementById('skipIntroBtn').click());await pg.waitForTimeout(600);await flush();
 console.log('início:',await ev(()=>({mode:S.mode,room:S.room,scripted:S.scripted,timer:S.timerOn})));
 // movimento com colisão: tenta andar para cima contra a mesa da sala 1
 await ev(()=>{p.x=503;p.y=262});await pg.keyboard.down('ArrowUp');await pg.waitForTimeout(600);await pg.keyboard.up('ArrowUp');
 console.log('colisão (deve parar em y≈239):',await ev(()=>Math.round(p.y)));
 let wrongDone=false;
 for(let r=0;r<5;r++){
  const n=await ev(()=>NODES[S.room].length);
  for(let i=0;i<n;i++){
   const idx=await ev(()=>S.nodes.findIndex((nd,k)=>!nd.hacked&&gateOpen(k)));
   const nd=await ev(i=>NODES[S.room][i],idx);await ev(([x,y])=>{p.x=x-12;p.y=y+30},[nd.x,nd.y]);
   // se estiver dentro de obstáculo, afasta
   await pg.keyboard.press('e');await pg.waitForTimeout(300);await flush();
   let modal=await ev(()=>S.modal);if(modal!=='quiz'){await pg.keyboard.press('e');await pg.waitForTimeout(300);await flush();modal=await ev(()=>S.modal)}
   if(modal!=='quiz'){console.log('FALHA: terminal não abriu em',r,idx,await ev(()=>({near:nearest(),p:[p.x,p.y]})));break}
   if(r===1&&!wrongDone){ // uma resposta errada para testar penalidade e contador
    wrongDone=true;const w=await ev(()=>S.cur.q.w[0]);await pg.click(`#qOpts .opt[data-v="${w}"]`);await pg.waitForTimeout(200);
    console.log('erro: dl=',await ev(()=>S.dl),'att=',await ev(()=>S.att),'fb=',await ev(()=>$('qFb').textContent.slice(0,60)));await sh('quiz_erro');
    await pg.click('#qNext');await pg.waitForTimeout(200)}
   const a=await ev(()=>S.cur.q.a);await pg.click(`#qOpts .opt[data-v="${a}"]`);await pg.waitForTimeout(250);
   if(r===0)await sh('quiz_ok');
   await pg.click('#qNext');await pg.waitForTimeout(500);await flush();
  }
  console.log(`sala ${r+1}: dígitos`,await ev(()=>codeStr()),'hud:',await ev(()=>$('qprog').textContent));
  if(r===4)break;
  await ev(()=>{p.x=870;p.y=262});await pg.waitForTimeout(100);await sh('porta'+r);
  await pg.keyboard.press('e');await pg.waitForTimeout(300);
  console.log(' modal:',await ev(()=>S.modal),'| padInfo:',await ev(()=>$('padInfo').textContent));
  if(r===2){await pg.keyboard.type('99');await pg.keyboard.press('Enter');await pg.waitForTimeout(300);console.log(' senha errada: dl=',await ev(()=>S.dl),'att',await ev(()=>S.att));await pg.waitForTimeout(800)}
  if(r===0)await sh('pad');
  const code=await ev(()=>S.nodes.map(n=>n.digit).join(''));await pg.keyboard.type(code);await pg.keyboard.press("Enter");await pg.waitForTimeout(2600);await flush();
  console.log(' destravada:',await ev(()=>S.unlocked),'dlPct:',await ev(()=>$('dlPct').textContent));
  if(r===1){ // derrota forçada nesta sala? não: testa game over na sala 2 antes de sair
  }
  await ev(()=>{p.x=870;p.y=262});await pg.keyboard.press('e');await pg.waitForTimeout(4500);await flush();
  console.log(' agora na sala',await ev(()=>S.room+1),'pos',await ev(()=>[Math.round(p.x),Math.round(p.y)]),'dentro de obstáculo?',await ev(()=>hits(p.x,p.y)));
 }
 // tela de derrota: força upload 100 na sala 5 (fase ainda não concluída? já concluída). Testa num estado isolado:
 await ev(()=>{S.room=3;resetLevel();S.timerOn=true;S.att.err=2;S.att.time=500;S.used=[1,2,3];S.dl=100;gameOver()});await pg.waitForTimeout(300);await sh('derrota');
 console.log('derrota:',await ev(()=>$('overTxt').textContent));
 await pg.click('#oRetry');await pg.waitForTimeout(300);console.log('retry mantém usadas:',await ev(()=>S.used),'pos',await ev(()=>[p.x,p.y]),'hits',await ev(()=>hits(p.x,p.y)));
 // final: volta ao núcleo e escolhe desligar
 await flush();await ev(()=>{S.room=4;S.done=4;resetLevel();S.nodes.forEach(n=>{n.hacked=true;n.digit=1});S.mode='play';showFinalChoice()});
 await pg.click('#bOff');await pg.waitForTimeout(500);
 for(let i=0;i<400&&(await ev(()=>S.mode))!=='end';i++){await pg.keyboard.press('Enter');await pg.waitForTimeout(120)}
 await pg.waitForTimeout(800);await sh('fim');console.log('fim: mode',await ev(()=>S.mode));console.log(await ev(()=>reportText()));
 console.log('erros JS:',errs.length?errs:'nenhum');await b.close();
})();
