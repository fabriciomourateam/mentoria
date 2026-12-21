const { chromium } = require('playwright'); const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
const dir=path.resolve(process.argv[2]);await p.goto('file://'+dir+'/reel.html',{waitUntil:'networkidle'});await p.waitForFunction(()=>document.body.dataset.ready==='1');
for(const t of process.argv.slice(3)){await p.evaluate(t=>setT(t),+t);await p.screenshot({path:`/tmp/snap_${path.basename(dir)}_${t}.jpg`,type:'jpeg',quality:70});}
await b.close();})();
