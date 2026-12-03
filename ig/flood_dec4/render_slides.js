const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:1500}});
await p.goto('file://'+process.cwd()+'/deck.html');await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
const s=await p.$$('.slide');for(let i=0;i<s.length;i++){await s[i].screenshot({path:`slide-${i+1}.png`});}
const ov=await p.$$eval('.slide',ss=>ss.map(x=>x.scrollHeight>x.clientHeight));console.log('overflow',ov,(await p.evaluate(()=>document.fonts.check('40px Playfair Display'))));await b.close();})();
