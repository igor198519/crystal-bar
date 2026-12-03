const { chromium } = require('playwright');
(async()=>{const S=process.argv[2];const b=await chromium.launch();const p=await b.newPage();
for(const [n,o] of [['single',{preferCSSPageSize:true}],['print',{preferCSSPageSize:true}],['a4',{preferCSSPageSize:true}]]){await p.goto('file://'+S+'/'+n+'.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.pdf({path:S+'/'+n+'.pdf',printBackground:true,...o});}
const q=await b.newPage({viewport:{width:1000,height:300},deviceScaleFactor:4});await q.goto('file://'+S+'/prev.html',{waitUntil:'networkidle'});await q.evaluate(()=>document.fonts.ready);await q.waitForTimeout(300);await q.screenshot({path:S+'/prev.png',fullPage:true});
await b.close();})();
