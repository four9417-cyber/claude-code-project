const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});const D=process.cwd()+'/prev/';
await p.goto('file://'+D+'p.html',{waitUntil:'load'});await p.evaluate(()=>document.fonts.ready);console.log(await p.evaluate(()=>[document.fonts.check("20px Prompt","ก"),document.fonts.check("20px Sarabun","ก")]));
for(const s of await p.$$('section')){const id=await s.getAttribute('id');await s.screenshot({path:D+id+'.png'});
console.log(id,await s.evaluate(e=>{const t=e.getBoundingClientRect().top;let m=0;for(const c of e.children){if(c.className=='src'||c.tagName=='ASIDE'||c.dataset.alt)continue;m=Math.max(m,c.getBoundingClientRect().bottom-t)}const s=e.querySelector('.src');return [m|0,s?(s.getBoundingClientRect().top-t)|0:0]}))}
await b.close()})()
