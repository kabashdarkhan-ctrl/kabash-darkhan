const {chromium}=require('playwright'),fs=require('fs');
const css=`<meta charset="utf-8"><style>@font-face{font-family:N;src:url("fonts/Nunito%255Bwght%255D.ttf");font-weight:200 1000}
*{margin:0;box-sizing:border-box}body{width:1920px;height:1080px;overflow:hidden;position:relative;font-family:N;font-weight:1000}
img{position:absolute;inset:0;width:100%;height:100%;filter:saturate(1.2) contrast(1.06) brightness(1.05)}
.t{position:absolute;left:0;right:0;text-align:center;line-height:1;white-space:nowrap}
b{font-weight:1000;-webkit-text-stroke:22px #1a0a05;paint-order:stroke fill;color:#fff;text-shadow:0 10px 26px #000a}b i{font-style:normal;color:#ffd21f}
.tag{position:absolute;font:900 40px N;color:#2b1838;background:#ffcf7a;border-radius:40px;padding:8px 30px 10px}</style>`;
const V={A:'<img src=fA.png><div class=t style="top:42px;font-size:196px"><b><i>309 ЖЫЛ</i> ҰЙЫҚТАДЫ!</b></div><div class=tag style="left:36px;bottom:36px">ҚҰРАН ҚАЗЫНАСЫ · 1-серия</div>',
B:'<img src=fB.png><div class=t style="bottom:54px;font-size:190px"><b>ҚАНША <i>ҰЙЫҚТАДЫ?</i></b></div><div class=tag style="left:36px;top:36px">ҚҰРАН ҚАЗЫНАСЫ · 1-серия</div>'};
(async()=>{const br=await chromium.launch();const p=await br.newPage({viewport:{width:1920,height:1080}});for(const k in V){fs.writeFileSync('c.html','<!DOCTYPE html>'+css+V[k]);await p.goto('file://'+__dirname+'/c.html');await p.evaluate(()=>document.fonts.ready);await p.evaluate(()=>{const b=document.querySelector('.t b'),t=b.parentNode;const w=b.getBoundingClientRect().width;if(w>1830)t.style.fontSize=parseFloat(t.style.fontSize)*1830/w+'px'});await p.screenshot({path:`1-seriya-muqaba-${k}.jpg`,quality:92,type:'jpeg'})}await br.close()})();
