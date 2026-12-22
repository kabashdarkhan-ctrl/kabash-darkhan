const {chromium}=require('playwright'),http=require('http'),fs=require('fs');
const srv=http.createServer((q,r)=>{const f='.'+q.url.split('?')[0];if(!fs.existsSync(f)){r.statusCode=404;return r.end()}r.setHeader('content-type',f.endsWith('.js')?'text/javascript':'text/html; charset=utf-8');fs.createReadStream(f).pipe(r)}).listen(0,async()=>{
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 await Promise.all([1,2,3].map(async w=>{for(let i=w;i<=9;i+=3)for(const k of'ab'){const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',i+k,e.message));p.on('console',m=>m.type()==='error'&&console.log(i+k,m.text().slice(0,300)));
  try{await p.goto(`http://127.0.0.1:${srv.address().port}/${i}${k}.html`);await p.waitForFunction('window.ready',null,{timeout:40000});
  const t0=Date.now();const u=await p.evaluate(([n,d,t])=>{init(n,d);return frame(t)},k==='a'?[4,12,5]:[20,12,5]);fs.writeFileSync(`${i}${k}.jpg`,Buffer.from(u.split(',')[1],'base64'));console.log(i+k,Date.now()-t0)}catch(e){console.log('FAIL',i+k,e.message.slice(0,200))}await p.close()}}));
 await b.close();srv.close()});
