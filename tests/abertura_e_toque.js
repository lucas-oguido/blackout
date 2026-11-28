const {chromium}=require('playwright');const path=require('path');
(async()=>{
 const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
 const pg=await b.newPage({viewport:{width:1140,height:860},hasTouch:true,isMobile:true});
 const errs=[];pg.on('pageerror',e=>errs.push(e.message));
 await pg.goto('file://'+path.resolve(process.argv[2]));await pg.waitForTimeout(300);
 await pg.click('#startBtn');
 const t0=Date.now();
 while(Date.now()-t0<150000){const st=await pg.evaluate(()=>({sc:S.scripted,d:S.dialogue,m:S.modal,ch:!!S.dchoice,pa:S.dpause,light:S.light,panel:S.panel,seated:S.seatedP}));
  if(!st.sc)break; if(st.d&&!st.pa)await pg.keyboard.press(st.ch?'1':'Enter'); else if(st.m)await pg.keyboard.press('Enter'); await pg.waitForTimeout(200);}
 console.log('tempo da abertura (s):',((Date.now()-t0)/1000).toFixed(0),'estado:',await pg.evaluate(()=>({sc:S.scripted,timer:S.timerOn,light:S.light,panel:S.panel,bar:$('bar').style.opacity})));
 await pg.screenshot({path:'play/pos_intro.png'});
  await pg.setViewportSize({width:844,height:390});await pg.waitForTimeout(300);
 const x0=await pg.evaluate(()=>p.x);
 await pg.evaluate(()=>{const el=document.getElementById('joy'),r=el.getBoundingClientRect(),cx=r.left+r.width/2,cy=r.top+r.height/2,o={pointerId:7,bubbles:true,pointerType:'touch',isPrimary:true};el.dispatchEvent(new PointerEvent('pointerdown',{...o,clientX:cx,clientY:cy}));el.dispatchEvent(new PointerEvent('pointermove',{...o,clientX:cx+r.width/2,clientY:cy}))});
 await pg.waitForTimeout(500);await pg.evaluate(()=>document.getElementById('joy').dispatchEvent(new PointerEvent('pointerup',{pointerId:7,bubbles:true})));
 console.log('analógico → moveu de',Math.round(x0),'para',Math.round(await pg.evaluate(()=>p.x)));
 await pg.screenshot({path:'play/touch.png'});
 console.log('erros JS:',errs.length?errs:'nenhum');await b.close();
})();
