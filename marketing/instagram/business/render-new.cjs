const { chromium } = require('playwright');
const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:8640,height:1350}});
for(const d of process.argv.slice(2)){const dir=path.join(__dirname,d);
await p.goto('file://'+dir+'/index.html',{waitUntil:'networkidle'});
await p.waitForFunction(()=>document.body.dataset.ready==='1');await p.waitForTimeout(300);
for(let i=0;i<8;i++){await p.screenshot({path:`${dir}/slide-0${i+1}.jpg`,type:'jpeg',quality:92,clip:{x:i*1080,y:0,width:1080,height:1350}});}
console.log('ok',d);}
await b.close();})();
