// node render-covers.mjs [deel-van-slug …] → covers/<slug>.jpg (1920x1080). Nieuwe cover = een regel in templates/tasje/covers.js.
const ROOT=new URL(".",import.meta.url).pathname.replace(/\/$/,"");
const {chromium}=await import('/opt/npm-tools/node_modules/playwright/index.mjs');const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1920,height:1080}});p.on('pageerror',e=>console.log(e.message));await p.goto('file://'+ROOT+'/covers.html');
const only=process.argv.slice(2);const ks=(await p.evaluate(()=>Object.keys(COV))).filter(k=>!only.length||only.some(o=>k.includes(o)));
for(const k of ks){await p.evaluate(k=>{document.getElementById('w').innerHTML=cover(COV[k])},k);await p.screenshot({path:`${ROOT}/covers/${k}.jpg`,type:'jpeg',quality:90})}
console.log(ks.length);await b.close();
