import sys
s=open(sys.argv[1]).read()
def rep(a,b,n=1):
    global s
    assert a in s,a[:80]; s=s.replace(a,b,n)
# --- toon materials
s=s.replace("new T.MeshStandardMaterial({","TM({")
rep("const mats={};","""const gmap=new T.DataTexture(new Uint8Array([120,120,205,255]),4,1,T.RedFormat);gmap.minFilter=gmap.magFilter=T.NearestFilter;gmap.needsUpdate=true;
const TM=o=>{const {roughness,metalness,flatShading,...q}=o;return new T.MeshToonMaterial({gradientMap:gmap,...q})};
const INK=new T.ShaderMaterial({side:T.BackSide,uniforms:{},vertexShader:'void main(){vec4 v=modelViewMatrix*vec4(position,1.);vec3 n=normalize(normalMatrix*normal);float d=length(v.xyz);v.xyz+=n*min(.0028*d,.028);gl_Position=projectionMatrix*v;}',fragmentShader:'void main(){gl_FragColor=vec4(.075,.04,.05,1.);}'});
const mats={};""")
rep("m.castShadow=m.receiveShadow=true;p.add(m);return m}","m.castShadow=m.receiveShadow=true;p.add(m);if(!(o&&(o.emissive||o.transparent||o.roughness||o.ink===0))&&g.type!=='CircleGeometry'&&g.type!=='PlaneGeometry'){const k=new T.Mesh(g,INK);m.add(k)}return m}")
rep("R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.22;","R.toneMapping=T.LinearToneMapping;R.toneMappingExposure=.98;")
# M(): strip ink option
rep("mats[k]=TM({color:c,roughness:.75,flatShading:false,...o})","mats[k]=TM({color:c,...o,ink:undefined})")
rep("const {roughness,metalness,flatShading,...q}=o","const {roughness,metalness,flatShading,ink,...q}=o")
# --- painted sky with cumulus clouds
i=s.index("fragmentShader:'uniform vec3 a,b;"); j=s.index("});",i)
s=s[:i]+"""fragmentShader:`uniform vec3 a,b;varying vec3 p;
 float h2(vec2 q){return fract(sin(dot(q,vec2(127.1,311.7)))*43758.5453);}
 float ns(vec2 q){vec2 i=floor(q),f=fract(q);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}
 float fb(vec2 q){float v=0.,k=.5;for(int i=0;i<5;i++){v+=k*ns(q);q=q*2.03+7.1;k*=.5;}return v;}
 void main(){vec3 d=normalize(p);float h=clamp(d.y*2.0,0.,1.);vec3 c=mix(b,a,pow(h,.75));float lum=dot(b,vec3(.3,.59,.11));
 if(lum>.22&&d.y>0.){vec2 q=vec2(atan(d.x,-d.z)*3.2,d.y*6.5);float n=fb(q+vec2(3.,0.));float cut=.47+.32*smoothstep(.12,.62,d.y)+.1*smoothstep(.06,0.,d.y);
  float m=smoothstep(cut,cut+.018,n);float up=fb(q+vec2(3.12,.34));float lit=smoothstep(.0,.03,n-up+.035);
  vec3 wc=mix(vec3(1.),b,.18),sc=mix(mix(a,b,.55),vec3(1.),.35);c=mix(c,mix(sc,wc,lit),m*.96);}
 gl_FragColor=vec4(c,1.);
 #include <colorspace_fragment>
 }`"""+s[j:]
# --- anime face
a=s.index(" const head=new T.Group();head.position.y=1.58;"); b=s.index(" const arms=[-1,1].map")
s=s[:a]+""" const head=new T.Group();head.position.y=1.57;head.scale.setScalar(1.22);p.add(head);
 mesh(face(new T.SphereGeometry(.27,40,30)),skin,0,0,0,head);const old=beard||o.old,ir=o.iris||['#6a3d1c','#3f6a4a','#7a4a22','#35507a'][~~rnd(0,4)];
 const eyes=[-1,1].map(q=>{const g1=face(new T.SphereGeometry(.2735,14,14,1.571+q*.4-.31,.62,1.17,.62));const m=new T.Mesh(g1,eyeMat(q,ir,old,0)),n=new T.Mesh(g1,eyeMat(q,ir,old,1));n.visible=false;head.add(m,n);return{m,n}});
 const shut=v=>eyes.forEach(e=>{e.m.visible=!v;e.n.visible=v});
 for(const q of[-1,1]){const br=box(.11,.017,.02,beard||hair,q*.105,.128,.238,head,{ink:0});br.rotation.y=q*.35;br.rotation.z=-q*.08;ball(.055,skin,q*.262,-.02,-.01,head).scale.set(.5,1,.7);
  const ch=ball(.04,'#f0705e',q*.158,-.092,.178,head,{transparent:true,opacity:.32});ch.scale.set(1,.5,.35)}
 const ns=mesh(new T.ConeGeometry(.013,.035,8),skin,0,-.05,.27,head,{ink:0});ns.rotation.x=.5;
 const mouth=mesh(new T.TorusGeometry(.036,.0055,6,18,2.2),'#7a2a24',0,-.112,.218,head,{ink:0});mouth.rotation.z=3.14+.47;
 const open=ball(.036,'#8a2626',0,-.142,.196,head,{ink:0});open.scale.set(1,.01,.45);open.visible=false;
 if(wrap){mesh(new T.SphereGeometry(.297,32,16,0,6.29,0,1.38),wrap,0,.045,-.02,head).rotation.x=-.34;const wb=mesh(new T.TorusGeometry(.272,.035,10,40),wrap,0,.115,-.005,head);wb.rotation.x=Math.PI/2-.3;
  if(!o.nocloth)mesh(new T.CapsuleGeometry(.07,.3,6,14),wrap,-.17,-.12,-.2,head).scale.z=.5}
 else{mesh(new T.SphereGeometry(.288,32,18,0,6.29,0,1.5),hair,0,.03,-.025,head).rotation.x=-.5;
  const curl=hair==='#3a2415';const lock=(x,y,z,l,w,rx,rz)=>{const k=mesh(new T.ConeGeometry(w,l,12),hair,x,y,z,head);k.rotation.order='YXZ';k.rotation.set(rx,Math.atan2(x,z)*.8,rz);k.scale.z=.55;return k};
  for(let i=0;i<7;i++){const u=(i-3)/3;lock(u*.21,.17-u*u*.05,.215-u*u*.085,.17+(i%2)*.055,.062,2.86,u*-.32+(i%2?.18:-.12))}
  for(const q of[-1,1]){lock(q*.262,.02,.07,.3,.055,3.1,q*.06);lock(q*.27,.05,-.06,.27,.075,3.2,q*.12)}
  for(let i=0;i<9;i++){const v=i/8*3.14;lock(Math.cos(v)*.25,.0+rnd(-.03,.05),-.05-Math.sin(v)*.22,.26,.085,3.14+(-.35)*Math.sin(v),Math.cos(v)*.4)}
  for(let i=0;i<(curl?13:7);i++){const v=i/(curl?13:7)*6.28+rnd(-.2,.2);const k=lock(Math.cos(v)*.12,.29,Math.sin(v)*.12-.04,curl?.13:.17,.07,Math.sin(v)*.95,-Math.cos(v)*.95)}}
 if(beard){const bd=ball(.17,beard,0,-.18,.075,head);bd.scale.set(1.08,.8,.88);const bt=mesh(new T.ConeGeometry(.1,.2,16),beard,0,-.31,.1,head);bt.rotation.x=3.0;mouth.position.set(0,-.105,.232);open.position.set(0,-.125,.222)}
"""+s[b:]
rep("// ---------- characters","""// ---------- characters
function face(g){const a=g.attributes.position;for(let i=0;i<a.count;i++){const y=a.getY(i),k=y<0?1-.42*Math.pow(-y/.27,1.7):1;a.setX(i,a.getX(i)*k);a.setZ(i,a.getZ(i)*(y<0?1-.2*Math.pow(-y/.27,1.7):1));if(y<0)a.setY(i,y*1.06)}g.computeVertexNormals();return g}
const eyeC={};function eyeMat(q,ir,old,shut){const key=[q,ir,!!old,shut].join();if(eyeC[key])return eyeC[key];const c=document.createElement('canvas');c.width=c.height=256;const x=c.getContext('2d');if(q<0){x.translate(256,0);x.scale(-1,1)}
 x.lineCap='round';x.strokeStyle=x.fillStyle='#160c0c';const h=old?.72:1;
 if(shut){x.lineWidth=13;x.beginPath();x.moveTo(36,140);x.quadraticCurveTo(125,196,222,134);x.stroke();x.lineWidth=8;x.beginPath();x.moveTo(205,150);x.lineTo(232,162);x.stroke()}
 else{x.save();x.translate(0,128*(1-h));x.scale(1,h);x.beginPath();x.moveTo(38,118);x.bezierCurveTo(60,28,190,18,222,98);x.bezierCurveTo(228,170,190,226,130,228);x.bezierCurveTo(76,226,44,180,38,118);x.fillStyle='#fffaf4';x.fill();x.clip();
  const g=x.createLinearGradient(0,50,0,222),C=new T.Color(ir),hx=k=>'#'+C.clone().multiplyScalar(k).getHexString();g.addColorStop(0,hx(.22));g.addColorStop(.5,hx(.9));g.addColorStop(1,'#'+C.clone().lerp(new T.Color('#ffd9a0'),.55).getHexString());
  x.fillStyle=g;x.beginPath();x.ellipse(122,132,58,82,0,0,7);x.fill();x.lineWidth=7;x.strokeStyle=hx(.16);x.stroke();x.fillStyle='#0d0607';x.beginPath();x.ellipse(122,130,25,40,0,0,7);x.fill();
  x.fillStyle='rgba(30,10,20,.28)';x.fillRect(0,0,256,76);x.fillStyle='#fff';x.beginPath();x.ellipse(98,94,21,27,-.3,0,7);x.fill();x.beginPath();x.ellipse(148,176,11,14,0,0,7);x.fill();x.restore();
  x.save();x.translate(0,128*(1-h));x.scale(1,h);x.strokeStyle='#160c0c';x.lineWidth=20;x.beginPath();x.moveTo(36,112);x.bezierCurveTo(60,26,190,16,226,98);x.stroke();x.lineWidth=11;x.beginPath();x.moveTo(222,90);x.lineTo(246,72);x.stroke();x.lineWidth=5;x.beginPath();x.moveTo(94,228);x.quadraticCurveTo(140,238,180,214);x.stroke();x.restore()}
 const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;return eyeC[key]=TM({map:t,transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2})}""")
rep("const blink=(t,ph)=>eyes.forEach(e=>e.scale.y=((t+ph*.9)%3.7)<.13?.12:1);","const blink=(t,ph)=>shut(((t+ph*.9)%3.7)<.13);")
rep("eyes.forEach(e=>e.scale.y=.1)","shut(true)")
# softer bloom for flat colour
rep("brightness(.8) contrast(1.6) blur(5px)","brightness(.75) contrast(1.7) blur(5px)");rep("out.globalAlpha=.3;","out.globalAlpha=.2;");rep("rgba(20,8,0,.38)","rgba(20,8,20,.2)")
open(sys.argv[2],'w').write(s)
s=open(sys.argv[2]).read()
rep("hair:'#16100b'}","hair:'#16100b',iris:'#6a3d1c'}");rep("skin:'#b97f58'}","skin:'#c08a62',iris:'#8a5320'}");rep("s:.95,bag:true}","s:.95,bag:true,iris:'#3f6a4a'}")
rep("['#6a3d1c','#3f6a4a','#7a4a22','#35507a'][~~rnd(0,4)]","['#6a3d1c','#4a2c18','#7a4a22'][~~rnd(0,3)]")
rep("x.lineTo(246,72)","x.lineTo(234,82)")
rep("const m=mesh(g,c,Math.cos(a)*r,h/2-2,Math.sin(a)*r);","const m=mesh(g,c,Math.cos(a)*r,h/2-2,Math.sin(a)*r,S,{ink:0});")
rep("emissive:'#ff7a1a',emissiveIntensity:2","emissive:'#ff5a10',emissiveIntensity:.55")
s=s.replace("'#f4dcae'","'#cfe9f5'").replace("'#5f9fd8'","'#3f93e0'").replace("'#f7dfb2'","'#d6ecf4'").replace("'#fbe3b4'","'#d6ecf4'").replace("'#fdeec4'","'#d3eefa'").replace("'#fbe8c0'","'#d3ebf7'")
rep(" out.drawImage(R.domElement,0,0);\n"," out.filter='saturate(1.32) contrast(1.05) brightness(1.04)';out.drawImage(R.domElement,0,0);out.filter='none';\n")
if 'function elephant' in s: rep("cyl(.29,.31,1.15,c,0,-.57,0,l,24);","cyl(.29,.31,1.15,c,0,-.57,0,l,24);ball(.292,c,0,0,0,l,{ink:0});")
open(sys.argv[2],'w').write(s)
s=open(sys.argv[2]).read()
rep("saturate(1.32)","saturate(1.16)")
rep("&&g.type!=='CircleGeometry'","&&!(g.parameters&&g.parameters.radiusTop<.016)&&g.type!=='CircleGeometry'")
if 'function elephant' in s:
    rep("p.arms[1].rotation.x=-1.75;p.arms[1].rotation.z=-.3","p.arms[1].rotation.x=-1.6;p.arms[1].rotation.z=.75")
    rep("p.arms[1].rotation.x=-2.5;p.arms[1].rotation.z=-.2","p.arms[1].rotation.x=-2.5;p.arms[1].rotation.z=.5")
open(sys.argv[2],'w').write(s)
