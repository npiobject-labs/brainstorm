const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/tradicional-zh.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);await p.evaluate(()=>document.fonts.ready);
await p.evaluate(()=>document.getAnimations().forEach(a=>a.pause()));
const set=t=>p.evaluate(t=>document.getAnimations().forEach(a=>a.currentTime=t),t);
const fps=30,anim=7;require('fs').mkdirSync(__dirname+'/f',{recursive:true});
for(let i=0;i<=fps*anim;i++){await set(i*1000/fps);await p.screenshot({path:`${__dirname}/f/${String(i).padStart(4,'0')}.png`});}
await b.close()})();
