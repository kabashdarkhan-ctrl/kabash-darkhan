const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),{spawn}=require('child_process');
const shots=require('./shots.json');
const [mode,...ids]=process.argv.slice(2);
const srv=http.createServer((q,r)=>{const f='.'+q.url.split('?')[0];if(!fs.existsSync(f)){r.statusCode=404;return r.end()}r.setHeader('content-type',f.endsWith('.js')?'text/javascript':'text/html; charset=utf-8');fs.createReadStream(f).pipe(r)}).listen(0,async()=>{
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']}),p=await b.newPage();
 p.on('pageerror',e=>{console.error('ERR',e.message);process.exit(1)});p.on('console',m=>{if(m.type()==='error')console.log(m.text())});
 await p.goto(`http://127.0.0.1:${srv.address().port}/scene.html`);await p.waitForFunction('window.ready',null,{timeout:30000});
 for(const id of ids.map(Number)){const s=shots[id-1];await p.evaluate(([n,d])=>init(n,d),[id,s.dur]);
  const nn=String(id).padStart(2,'0');
  if(mode==='still'){const t0=Date.now();const u=await p.evaluate(t=>frame(t),s.dur*.6);fs.writeFileSync(`still${nn}.jpg`,Buffer.from(u.split(',')[1],'base64'));console.log(id,Date.now()-t0,'ms');continue}
  const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate','24','-c:v','mjpeg','-i','-','-vf','scale=1920:1080:flags=lanczos','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-threads','2',`v${nn}.mp4`],{stdio:['pipe','inherit','inherit']});
  const n=Math.round(s.dur*24);for(let i=0;i<n;i++){const u=await p.evaluate(t=>frame(t),i/24);if(!ff.stdin.write(Buffer.from(u.split(',')[1],'base64')))await new Promise(r=>ff.stdin.once('drain',r))}
  ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log('done',id)}
 await b.close();srv.close()});
