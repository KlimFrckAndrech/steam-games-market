const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();
for(const [suf,w,h] of [['desktop',1440,900],['tablet',768,1024],['mobile',360,800]]){
 const ctx=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:1});const p=await ctx.newPage();
 for(const n of ['index','catalog','game','prices','platforms','wishlist','about']){
  await p.goto('file://'+path.resolve(__dirname,n+'.html'));
  const ov=await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);
  if(ov>0)console.log('OVERFLOW',n,suf,ov);
  await p.screenshot({path:path.resolve(__dirname,'../figures/mockups/'+n+'-'+suf+'.png'),fullPage:true});}
 await ctx.close();}
await b.close();})();
