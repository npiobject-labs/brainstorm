const {chromium}=require('playwright');const [html,dir]=process.argv.slice(2);(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/'+html);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);await p.evaluate(()=>document.fonts.ready);
await p.evaluate(()=>document.getAnimations().forEach(a=>a.pause()));
const fps=30,total=15.5,congela=7000;require('fs').mkdirSync(dir,{recursive:true});
for(let i=0;i<Math.round(fps*total);i++){const t=i*1000/fps;
 await p.evaluate(([t,c])=>document.getAnimations().forEach(a=>a.currentTime=(a.animationName==='fall'?t:Math.min(t,c))),[t,congela]);
 await p.screenshot({path:`${dir}/${String(i).padStart(4,'0')}.png`});}
await b.close()})();
