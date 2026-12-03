const { chromium } = require('playwright');
(async()=>{const S=process.argv[2];const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+S+'/a3.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
await p.pdf({path:S+'/a3.pdf',printBackground:true,preferCSSPageSize:true});await b.close();})();
