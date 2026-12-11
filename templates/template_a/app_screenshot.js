const {chromium}=require('playwright');(async()=>{
const b=await chromium.launch();const c=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:3,timezoneId:'America/Los_Angeles'});
await c.route(/supabase|googletagmanager|google-analytics|functions\/v1|rest\/v1/,r=>r.abort());
await c.addInitScript(()=>{localStorage.setItem('oaam_user',JSON.stringify({firstName:'Test',first_name:'Test',phone:'0000000000',savedEvents:[],county:'marin'}));localStorage.setItem('oaam_county','marin');});
await c.clock.install({time:new Date(process.argv[3]+'T07:00:00-08:00')});const p=await c.newPage();p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('http://localhost:8765/index.html');await p.waitForFunction(()=>window.allEvents&&allEvents.length>0,{timeout:20000}).catch(()=>console.log('noevents'));
await p.waitForTimeout(2500);await p.evaluate(()=>{window.logActivity=()=>{};window.dbUpdateUser=()=>{};});
await p.screenshot({path:process.argv[2]+'/app_home.png'});await b.close();})();
