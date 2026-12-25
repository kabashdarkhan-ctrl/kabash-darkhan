import re
soft={'a':open('../render/scene.html').read(),'b':open('../ep2/scene.html').read()}
ani={'a':open('../anime/scene.html').read(),'b':open('../an2/scene.html').read()}
def r(s,a,b):
    assert a in s,a[:60]; return s.replace(a,b,1)
FILT="out.filter='saturate(1.16) contrast(1.05) brightness(1.04)'"
POST="""
const px=f=>{const c=document.getElementById('out'),x=c.getContext('2d'),I=x.getImageData(0,0,W,H),d=I.data,o=new Uint8ClampedArray(d);f(o,d);x.putImageData(I,0,0)};
const lum=(o,i)=>(o[i]*.3+o[i+1]*.59+o[i+2]*.11);
const N=(()=>{let q=7;const g=[...Array(65536)].map(()=>{q=q*16807%2147483647;return q/2147483647});const v=(x,y)=>g[((y&255)<<8)|(x&255)];return(x,y)=>{const a=Math.floor(x),b=Math.floor(y),u=x-a,w=y-b,s=u*u*(3-2*u),t=w*w*(3-2*w);return (v(a,b)*(1-s)+v(a+1,b)*s)*(1-t)+(v(a,b+1)*(1-s)+v(a+1,b+1)*s)*t}})();
const sob=(o,x,y,k=1)=>{const l=(a,b)=>lum(o,4*(Math.min(H-1,Math.max(0,b))*W+Math.min(W-1,Math.max(0,a))));return Math.abs(l(x+k,y)-l(x-k,y))+Math.abs(l(x,y+k)-l(x,y-k))};
const kuwa=(o,d,R)=>{for(let y=0;y<H;y++)for(let x=0;x<W;x++){let best=1e9,br=0,bg=0,bb=0;for(let q=0;q<4;q++){let r=0,g=0,b=0,s=0,s2=0,n=0;for(let j=0;j<=R;j++)for(let i=0;i<=R;i++){const X=Math.min(W-1,Math.max(0,x+(q&1?i:-i))),Y=Math.min(H-1,Math.max(0,y+(q&2?j:-j))),k=4*(Y*W+X),l=lum(o,k);r+=o[k];g+=o[k+1];b+=o[k+2];s+=l;s2+=l*l;n++}const v=s2/n-(s/n)**2;if(v<best){best=v;br=r/n;bg=g/n;bb=b/n}}const k=4*(y*W+x);d[k]=br;d[k+1]=bg;d[k+2]=bb}};
const post={
 water(){px((o,d)=>{const sh=new Uint8ClampedArray(o);for(let y=0;y<H;y++)for(let x=0;x<W;x++){const X=Math.min(W-1,Math.max(0,x+Math.round((N(x/14,y/14)-.5)*9))),Y=Math.min(H-1,Math.max(0,y+Math.round((N(x/14+90,y/14)-.5)*9)));for(let c=0;c<3;c++)sh[4*(y*W+x)+c]=o[4*(Y*W+X)+c]}kuwa(sh,d,5)});
  px((o,d)=>{for(let y=0;y<H;y++)for(let x=0;x<W;x++){const k=4*(y*W+x),e=Math.min(1,sob(o,x,y,2)/90),bl=N(x/70,y/70)*.6+N(x/22,y/22)*.4,g=.94+.09*N(x/1.4,y/1.4),m=Math.min(x,W-x,y,H-y)+(N(x/18,y/18)-.5)*50,f=Math.min(1,Math.max(0,(m-14)/14));for(let c=0;c<3;c++){let v=o[k+c]/255;v=1-(1-v)*(.62+.5*bl);v=v*.9+.1;v*=1-e*.3;const pap=[.985,.965,.92][c];d[k+c]=255*g*(pap*(1-f)+v*pap*f)}}})},
 manga(){px((o,d)=>{for(let y=0;y<H;y++)for(let x=0;x<W;x++){const k=4*(y*W+x),l=lum(o,k)/255,s=5,u=((x+y)*.7071)%s-s/2,v=((x-y)*.7071+2000)%s-s/2,r=Math.sqrt(u*u+v*v),t=Math.max(0,(.74-l)*1.05);let c=l<.2?14:(r<t*s*.62?26:250);d[k]=c;d[k+1]=c;d[k+2]=c}})},
 pixel(){const c=document.createElement('canvas');c.width=256;c.height=144;const q=c.getContext('2d');q.drawImage(document.getElementById('out'),0,0,256,144);const I=q.getImageData(0,0,256,144),B=[0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5];for(let i=0;i<256*144;i++){const b=(B[((i>>8)%4)*4+i%4]/16-.5)*14;for(let k=0;k<3;k++)I.data[i*4+k]=Math.round((I.data[i*4+k]*1.05+b)/32)*32}q.putImageData(I,0,0);out.imageSmoothingEnabled=false;out.drawImage(c,0,0,W,H);out.imageSmoothingEnabled=true},
 pencil(){px((o,d)=>{for(let y=0;y<H;y++)for(let x=0;x<W;x++){const k=4*(y*W+x),j=(N(x/9,y/9)-.5)*3|0,l=lum(o,k)/255,e=Math.min(1,sob(o,x+j,y,1)/70);const h1=Math.abs(((x+y+N(x/20,y/20)*8)%7)-3.5)/3.5,h2=Math.abs(((x-y+4000+N(x/25,y/25)*8)%7)-3.5)/3.5,g=N(x/1.3,y/1.3);let ink=0;if(l<.72)ink=Math.max(ink,(1-h1)*(.72-l)*1.5);if(l<.42)ink=Math.max(ink,(1-h2)*(.5-l)*2);ink=Math.min(1,Math.max(ink*(.5+g*.8),e*(.65+g*.45)));for(let c=0;c<3;c++){const pap=[250,245,232][c]-g*9,tint=pap*(1-.38)+o[k+c]*.38+12;d[k+c]=Math.min(pap,tint)*(1-ink)+[52,46,50][c]*ink}}})},
 paper(){px((o,d)=>{for(let y=0;y<H;y++)for(let x=0;x<W;x++){const k=4*(y*W+x),g=(N(x/1.6,y/1.6)-.5)*20+(N(x/7,y/2.2)-.5)*14;for(let c=0;c<3;c++)d[k+c]=o[k+c]*1.02+g}})},
 none(){}};
"""
def withpost(s,name): 
    s=r(s,"let cur,info;",POST+"let cur,info;")
    return r(s," return document.getElementById('out').toDataURL"," post.%s();return document.getElementById('out').toDataURL"%name)
V={}
for k in 'ab':
    V['1'+k]=soft[k]; V['2'+k]=ani[k]
    w=ani[k].replace(".0028*d,.028","'+'.0011*d,.011").replace("vec4(.075,.04,.05,1.)","vec4(.32,.2,.17,1.)"); w=w.replace("'+'","")
    V['3'+k]=withpost(w,'water')
    # clay
    c=soft[k]
    c=r(c,"const mats={};","const bt=(()=>{const c=document.createElement('canvas');c.width=c.height=256;const x=c.getContext('2d');x.fillStyle='#808080';x.fillRect(0,0,256,256);let q=5;const R=()=>(q=q*16807%2147483647)/2147483647;for(let i=0;i<260;i++){const r=6+R()*22,X=R()*256,Y=R()*256,v=R()>.5?255:0,g=x.createRadialGradient(X,Y,0,X,Y,r);g.addColorStop(0,`rgba(${v},${v},${v},.35)`);g.addColorStop(1,`rgba(${v},${v},${v},0)`);x.fillStyle=g;x.fillRect(0,0,256,256)}x.lineWidth=1.3;for(let i=0;i<14;i++){const X=R()*256,Y=R()*256;for(let k=1;k<7;k++){x.strokeStyle='rgba(30,30,30,.4)';x.beginPath();x.ellipse(X,Y,k*3.2,k*4.4,R()*.2+i,0,5);x.stroke()}}const t=new T.CanvasTexture(c);t.wrapS=t.wrapT=T.RepeatWrapping;return t})();\nconst mats={};")
    c=r(c,"roughness:.75,flatShading:false","roughness:.48,bumpMap:bt,bumpScale:2.2,flatShading:false")
    V['4'+k]=c
    p=ani[k].replace(".0028*d,.028",".0052*d,.05").replace("vec4(.075,.04,.05,1.)","vec4(.99,.97,.92,1.)").replace("[120,120,205,255]","[190,190,190,255]").replace("d.shadow.radius=4","d.shadow.radius=2")
    V['5'+k]=withpost(p,'paper')
    V['6'+k]=withpost(ani[k],'manga')
    # shadow theatre
    t=ani[k]
    t=r(t,"R.render(S,cam);","SH();R.render(S,cam);")
    t=r(t,"let cur,info;","""const blk=new T.MeshBasicMaterial({color:'#120805',side:T.DoubleSide});const SH=()=>{S.fog=new T.Fog('#ffb04a',5,58);S.background=null;S.traverse(o=>{if(!o.isMesh&&!o.isSprite)return;if(o.material===INK||(o.material.map&&o.material.transparent)||o.geometry?.type==='PlaneGeometry'){o.visible=false;return}if(o.isSprite){o.visible=false;return}if(o.material.uniforms&&o.material.side===T.BackSide){o.material=new T.ShaderMaterial({side:T.BackSide,depthWrite:false,vertexShader:'varying vec4 q;void main(){gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);q=gl_Position;}',fragmentShader:'varying vec4 q;void main(){vec2 u=q.xy/q.w;float d=length(u*vec2(1.2,1.)-vec2(0.,.1));vec3 c=mix(vec3(1.,.86,.5),vec3(.85,.3,.08),smoothstep(.1,1.35,d));gl_FragColor=vec4(c,1.);}'});return}if(o.material.uniforms)return;o.material=blk})};let cur,info;""")
    V['7'+k]=t
    V['8'+k]=withpost(ani[k].replace(".0028*d,.028",".0045*d,.045"),'pixel')
    V['9'+k]=withpost(ani[k],'pencil')
for n,s in V.items(): open(n+'.html','w').write(s)
