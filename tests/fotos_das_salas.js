const {chromium}=require('playwright');
(async()=>{
 const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--autoplay-policy=no-user-gesture-required']});
 const pg=await b.newPage({viewport:{width:1140,height:760}});
 const file=process.argv[2],out=process.argv[3]||'shots';
 pg.on('pageerror',e=>console.log('PAGEERROR',e.message));pg.on('console',m=>{if(m.type()==='error')console.log('CONSOLE',m.text())});
 await pg.goto('file://'+require('path').resolve(file));
 await pg.waitForTimeout(500);
 require('fs').mkdirSync(out,{recursive:true});
 // pula abertura e tira foto de cada sala (sem HUD/diálogo: escondo via CSS)
 await pg.evaluate(()=>document.getElementById('skipIntroBtn').click());await pg.waitForTimeout(800);
 await pg.evaluate(()=>{$('dialogue').style.display='none';S.dialogue=false;S.scripted=false;S.mode='play'});
 for(let r=0;r<5;r++){
  await pg.evaluate(r=>{S.room=r;S.light=.2;resetLevel();S.timerOn=false;p.x=480;p.y=420;CFG.SHOW_COLLISION=true;},r);
  await pg.waitForTimeout(400);
  await pg.screenshot({path:`${out}/room${r}.png`,clip:{x:0,y:0,width:1140,height:760}});
 }
 await b.close();
})();
