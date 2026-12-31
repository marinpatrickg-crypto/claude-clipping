const {chromium}=require('playwright'),fs=require('fs');const [,,dir,stills]=process.argv;fs.mkdirSync(dir,{recursive:true});
(async()=>{const b=await chromium.launch();const N=570;const list=stills?stills.split(',').map(x=>Math.round(x*30)):[...Array(N).keys()];
await Promise.all([0,1,2,3].map(async w=>{const p=await b.newPage();p.on('pageerror',e=>{console.error(e);process.exit(1)});await p.goto('file://'+__dirname+'/scene.html');await p.evaluate(()=>document.fonts.load('100px Anton'));
for(let i=w;i<list.length;i+=4){const d=await p.evaluate(t=>{render(t);return c.toDataURL('image/jpeg',.95)},list[i]/30);fs.writeFileSync(`${dir}/${String(stills?i:list[i]).padStart(4,'0')}.jpg`,Buffer.from(d.split(',')[1],'base64'))}}));await b.close()})()
