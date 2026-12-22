# shared set pieces, actors and lights for the glowing-eye episodes; exec'd by nur.py
import sys,os,math,random,time,bpy
from mathutils import Vector,Matrix
from scipy.ndimage import map_coordinates
SRC=open('scene.py').read().replace('from doll import','from doll2 import')
_i=SRC.index("for sd in(-1,1):\n    y=-1.");_j=SRC.index("WHO={'close'")
_a=SRC.index("    em=glow((1,.55,.2),14)");_b=SRC.index("if style=='G': bg.inputs")
HEAD,STREET=SRC[:_i],SRC[_i:_j];LANT='\n'.join(l[4:] for l in SRC[_a:_b].split('\n'))
_v=sys.argv;sys.argv=['scene.py','N','trio','6','960'];exec(HEAD);sys.argv=_v
from doll2 import doll,DOLLS,arm,eyes,matte,glow
BC=bpy.context.collection
def sm(a,b,t): x=min(1,max(0,(t-a)/(b-a)));return x*x*x*(x*(6*x-15)+10)
def key(t,ks):
    v=np.array(ks[0][1],float)
    for (ta,va),(tb,vb) in zip(ks,ks[1:]):
        if t>=ta: v=np.array(va,float)+(np.array(vb,float)-np.array(va,float))*sm(ta,tb,t)
    return v
def noise3(P,sc,seed,o=3):
    r=np.random.default_rng(seed);G=r.uniform(-1,1,(32,32,32)).astype('f4');s=0;a=1.
    for k in range(o): s=s+a*map_coordinates(G,(P/sc*2**k+7.3*k).reshape(-1,3).T,order=1,mode='grid-wrap').reshape(P.shape[:-1]);a*=.5
    return s
def noise2(x,y,sc,seed,o=4): return noise3(np.stack([x,y,np.zeros_like(x)+.37*sc],-1),sc,seed,o)
def empty(loc=(0,0,0),par=None):
    o=bpy.data.objects.new('e',None);BC.objects.link(o);o.location=loc;o.parent=par;return o
def ball(loc,r,mat,sc=(1,1,1),par=None,sub=3):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub,radius=r,location=loc);o=bpy.context.object;o.scale=sc;o.data.materials.append(mat);o.data.shade_smooth()
    if par: o.parent=par
    return o
def inst(o,loc,rz=0,sc=1,par=None):
    n=o.copy();BC.objects.link(n);n.location=loc;n.rotation_euler=(0,0,rz);n.scale=(sc,)*3 if np.isscalar(sc) else sc;n.parent=par;return n
def cyl(a,b,r,mat,r2=None,n=32,par=None):
    a=Vector(a);b=Vector(b);bpy.ops.mesh.primitive_cone_add(vertices=n,radius1=r,radius2=r if r2 is None else r2,depth=(b-a).length,location=(a+b)/2);o=bpy.context.object;o.rotation_euler=(b-a).to_track_quat('Z','Y').to_euler();o.data.materials.append(mat);o.data.shade_smooth()
    m=o.modifiers.new('b','BEVEL');m.width=min(r*.25,.03);m.segments=2
    if par:o.parent=par
    return o
# ---- materials that can change season: colour value and snow amount
def smat(col,rough=.92,scale=3.,bump=.5,dist=.05,amt=.25,snow=False,coord='Object'):
    m,t,b=nt('smat');b.inputs['Roughness'].default_value=rough;c,n,bp=noisebump(t,b,scale,bump,dist,coord=coord)
    rgb=N(t,'ShaderNodeRGB');rgb.outputs[0].default_value=lin(col)+[1];r=N(t,'ShaderNodeMapRange');r.inputs['From Min'].default_value=.3;r.inputs['From Max'].default_value=.7;r.inputs['To Min'].default_value=1-amt;r.inputs['To Max'].default_value=1+amt;t.links.new(n.outputs[0],r.inputs['Value'])
    mu=N(t,'ShaderNodeVectorMath',operation='SCALE');t.links.new(rgb.outputs[0],mu.inputs[0]);t.links.new(r.outputs[0],mu.inputs['Scale']);m['c']=rgb.name
    if snow:
        g=N(t,'ShaderNodeNewGeometry');sp=N(t,'ShaderNodeSeparateXYZ');t.links.new(g.outputs['Normal'],sp.inputs[0]);q=N(t,'ShaderNodeMapRange');q.inputs['From Min'].default_value=.25;q.inputs['From Max'].default_value=.6;t.links.new(sp.outputs[2],q.inputs['Value']);v=N(t,'ShaderNodeValue');v.outputs[0].default_value=0;m['s']=v.name
        k=N(t,'ShaderNodeMath',operation='MULTIPLY');t.links.new(q.outputs[0],k.inputs[0]);t.links.new(v.outputs[0],k.inputs[1]);mx=N(t,'ShaderNodeMix',data_type='RGBA');t.links.new(k.outputs[0],mx.inputs[0]);t.links.new(mu.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=(.80,.84,.92,1);t.links.new(mx.outputs[2],b.inputs['Base Color'])
    else: t.links.new(mu.outputs[0],b.inputs['Base Color'])
    return m
def setc(m,c): m.node_tree.nodes[m['c']].outputs[0].default_value=[*c[:3],1]
def sets(m,s): m.node_tree.nodes[m['s']].outputs[0].default_value=float(s)
def mixc(a,b,k): return [x+(y-x)*k for x,y in zip(lin(a),lin(b))]
# ---- terrain, rock, plants
def field(H,x0,x1,y0,y1,nx,ny,mat,name='ground'):
    X,Y=np.meshgrid(np.linspace(x0,x1,nx),np.linspace(y0,y1,ny),indexing='ij');Z=H(X,Y);ix=np.arange(nx*ny).reshape(nx,ny)
    return poly(name,np.column_stack([X.ravel(),Y.ravel(),Z.ravel()]),np.stack([ix[:-1,:-1],ix[1:,:-1],ix[1:,1:],ix[:-1,1:]],-1).reshape(-1,4),mat)
SAND='#cfa06a'
def rocks(n,area,mat,rr=(.05,.25),H=lambda x,y:0,avoid=None,seed=1):
    r=random.Random(seed);base=[]
    for k in range(5):
        v,f=iso(lambda P:np.linalg.norm(P*[1,1.15,1.35],axis=-1)-.8+.3*noise3(P,1.1,40+k,2),(-1.3,)*3,(1.3,)*3,26);o=poly('rock',v,f,mat);o.location=(0,0,-50);base.append(o)
    i=0;c=0
    while i<n and c<n*20:
        c+=1;x=r.uniform(area[0],area[1]);y=r.uniform(area[2],area[3]);s=r.uniform(*rr)
        if avoid and avoid(x,y,s): continue
        inst(base[i%5],(x,y,float(H(x,y))+s*.2),r.uniform(0,6.3),s);i+=1
def tree(mat_leaf,mat_trunk,seed=1,nl=5200,h=2.6):
    r=np.random.default_rng(seed);root=empty()
    tube('trunk',[(0,0,-.1),(.06,.02,h*.3),(-.04,.03,h*.6),(.03,0,h*.85)],[.17,.12,.09,.04],mat_trunk,root,.12,seed,na=20,n=40)
    blobs=[(0,0,h*.95,.85)]+[(math.cos(a)*.62,math.sin(a)*.62,h*.72+r.uniform(-.1,.35),r.uniform(.5,.68)) for a in np.linspace(0,6.28,7)[:-1]+r.uniform(0,1)]
    V=[];F=[]
    for k in range(nl):
        b=blobs[k%len(blobs)];d=r.normal(size=3);d/=np.linalg.norm(d);p=np.array(b[:3])+d*b[3]*r.uniform(.72,1.05)*np.array([1,1,.82]);u=np.cross(d,r.normal(size=3));u/=np.linalg.norm(u);w=np.cross(d,u)+d*.5*r.uniform(-1,1);s=r.uniform(.06,.11);i=len(V)
        V+=[p-u*s,p-w*s*.5,p+u*s,p+w*s*.5];F.append((i,i+1,i+2,i+3))
    poly('leaves',np.array(V),np.array(F),mat_leaf,par=root)
    for b in blobs: ball(b[:3],b[3]*.78,mat_leaf,(1,1,.82),root,3)
    return root
def clone(root,loc,rz=0,sc=1):
    n=empty(loc);n.rotation_euler=(0,0,rz);n.scale=(sc,)*3
    for c in root.children: k=c.copy();BC.objects.link(k);k.parent=n
    return n
def flowers(n,area,cols,H=lambda x,y:0,avoid=None,seed=3,h=(.12,.3)):
    r=random.Random(seed);st=smat('#5d8a35',.7,20,.1,.002);out=[];bases=[]
    for c in cols:
        m=smat(c,.6,30,.1,.002,.1);V=[];F=[]
        for k in range(6):
            a=k/6*6.283;da=.42;i=len(V);V+=[(0,0,0)]+[(math.cos(a+q*da)*R,math.sin(a+q*da)*R,z) for q,R,z in((-1,.55,.12),(-.5,1,.22),(.5,1,.22),(1,.55,.12))];F.append((i,i+1,i+2,i+3,i+4))
        o=poly('petal',np.array(V),F,m);o.location=(0,0,-50);bases.append(o)
    mid=ball((0,0,-50),.3,plain('#e0a52c',.6),(1,1,.6),None,2);stem=cyl((0,0,-51),(0,0,-50),.012,st,n=6)
    i=0
    while i<n:
        x=r.uniform(area[0],area[1]);y=r.uniform(area[2],area[3])
        if avoid and avoid(x,y,.1): i+=1;continue
        g=empty((x,y,float(H(x,y))));hh=r.uniform(*h);s=r.uniform(.07,.11);p=inst(bases[i%len(bases)],(0,0,hh),r.uniform(0,6),s,g);p.rotation_euler=(r.uniform(-.5,.2),r.uniform(-.3,.3),r.uniform(0,6));inst(mid,(0,0,hh+.012),0,s,g);q=inst(stem,(0,0,hh/2),0,(1,1,hh),g);q.rotation_euler=(0,0,0);out.append(g);i+=1
    return out
def grass(n,area,mat,H=lambda x,y:0,avoid=None,seed=5,h=.22,nb=40):
    r=random.Random(seed);bases=[]
    for k in range(4):
        V=[];F=[]
        for j in range(nb):
            a=r.uniform(0,6.28);x,y=r.gauss(0,.13),r.gauss(0,.13);l=h*r.uniform(.5,1.1);dx,dy=math.cos(a)*l*.45,math.sin(a)*l*.45;w=.009;px,py=-math.sin(a)*w,math.cos(a)*w;i=len(V);V+=[(x-px,y-py,0),(x+px,y+py,0),(x+dx*.35+px*.8,y+dy*.35+py*.8,l*.6),(x+dx*.35-px*.8,y+dy*.35-py*.8,l*.6),(x+dx,y+dy,l)];F+=[(i,i+1,i+2,i+3),(i+3,i+2,i+4)]
        o=poly('grass',np.array(V),F,mat);o.location=(0,0,-50);bases.append(o)
    for i in range(n):
        x=r.uniform(area[0],area[1]);y=r.uniform(area[2],area[3])
        if avoid and avoid(x,y,.1): continue
        inst(bases[i%4],(x,y,float(H(x,y))-.01),r.uniform(0,6.3),r.uniform(.8,1.5))
def hills(mat,seed=2,y0=45,y1=120,x=95,hmax=26,n=16):
    r=random.Random(seed);C=[(r.uniform(-x,x)*.9,r.uniform(y0+15,y1-12),r.uniform(.5,1)*hmax,r.uniform(8,15)) for _ in range(n)]
    def H(X,Y):
        h=np.zeros_like(X)
        for a,b,c,w in C: h=np.maximum(h,c*np.exp(-(np.hypot(X-a,Y-b)/w)**1.25))
        return h*(1+.28*noise2(X,Y,9,seed+3))-.4
    return field(H,-x,x,y0,y1,230,130,mat,'hills')
def fire(loc,k=1.):
    g=empty(loc)
    for a in range(5): cyl((math.cos(a*1.26)*.24,math.sin(a*1.26)*.24,.04),(math.cos(a*1.26+3)*.10,math.sin(a*1.26+3)*.10,.12),.035,wood,par=g)
    fl=[]
    for col,e,s in(((1,.16,.01),1.1,.85),((1,.34,.03),2.0,.60),((1,.62,.14),3.6,.34)):
        m=glow(col,e);v=lathe('fl',[(0,.05,1),(.06,.13,1),(.16,.11,1),(.28,.05,1),(.40,.004,1)],m,par=g,na=40,nz=30);v.scale=(s,s,s);v.location=(0,-.03*(1-s),.06);fl.append((v,s))
    d=bpy.data.lights.new('f','POINT');d.energy=70*k;d.color=(1,.52,.20);d.shadow_soft_size=.14;o=bpy.data.objects.new('f',d);BC.objects.link(o);o.location=(loc[0],loc[1],loc[2]+.42)
    def up(t):
        for i,(v,s) in enumerate(fl): v.scale=(s*(1+.10*math.sin(t*11+i*2)),s*(1+.1*math.sin(t*9+i)),s*(1+.16*math.sin(t*13+i*1.7)+.08*math.sin(t*21+i)));v.rotation_euler=(.07*math.sin(t*7+i),.07*math.sin(t*8.3+i*2),t*.8)
        d.energy=70*k*(1+.07*math.sin(t*12)+.05*math.sin(t*19.3))
    up.light=d;up.root=g;return up
# ---- world and camera
def world(elev=7,rot=230,k=.30):
    w=bpy.data.worlds.new('w');S.world=w
    try:w.use_nodes=True
    except Exception:pass
    t=w.node_tree;bg=next(n for n in t.nodes if n.type=='BACKGROUND');sk=t.nodes.new('ShaderNodeTexSky');sk.sky_type='MULTIPLE_SCATTERING';sk.sun_disc=False;sk.sun_elevation=math.radians(elev);sk.sun_rotation=math.radians(rot);t.links.new(sk.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=k;return bg,sk
def night(k=.55,stars=True):
    w=bpy.data.worlds.new('w');S.world=w
    try:w.use_nodes=True
    except Exception:pass
    t=w.node_tree;bg=next(n for n in t.nodes if n.type=='BACKGROUND');bg.inputs[1].default_value=k;base=(.035,.075,.22,1);bg.inputs[0].default_value=base
    if stars:
        tc=t.nodes.new('ShaderNodeTexCoord');vo=t.nodes.new('ShaderNodeTexVoronoi');vo.inputs['Scale'].default_value=95;rp=t.nodes.new('ShaderNodeValToRGB');e=rp.color_ramp.elements;e[0].position=.05;e[0].color=(9,8.5,7,1);e[1].position=.13;e[1].color=base;t.links.new(tc.outputs['Generated'],vo.inputs['Vector']);t.links.new(vo.outputs['Distance'],rp.inputs[0]);t.links.new(rp.outputs[0],bg.inputs[0])
    return bg
def Lt(ty,loc,tgt,e,col,size):
    d=bpy.data.lights.new('l',ty);d.energy=e;d.color=col
    if ty=='SUN':d.angle=size
    elif ty=='AREA':d.size=size
    else:d.shadow_soft_size=size
    o=bpy.data.objects.new('l',d);BC.objects.link(o);aim(o,loc,tgt);return o
def aim(o,loc,tgt): o.location=loc;o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);BC.objects.link(co);S.camera=co;cam.dof.use_dof=True;cam.clip_end=600
def camera(loc,tg,lens=47,f=2.4,focus=None): aim(co,loc,tg);cam.lens=lens;cam.dof.aperture_fstop=f;cam.dof.focus_distance=(Vector(loc)-Vector(focus or tg)).length
# ---- actors
CAST=dict(A=dict(tunic='#f3e8d6',cloak='#1c5c46',seed=1,s=1.,hat='wrap',hatc='#f0e2c4',belt='#7a4c2c'),
 B=dict(tunic='#ecd9b6',cloak='#264a88',seed=2,s=.88,hat='cap',hatc='#274070',hat2='#e2c27a',bag=True,belt='#6b4527'),
 C=dict(tunic='#f6ecdc',cloak='#9a3524',seed=3,s=1.03,hat='tail',hatc='#bd8526'))
TOWN=[dict(tunic='#eadcc4',cloak=c,seed=5+i,hat=h,hatc=k,s=s,belt=b) for i,(c,h,k,s,b) in enumerate((('#8a5f38','wrap','#e9dcc0',1.05,'#4b2f1c'),('#5e4f80','cap','#3f3560',.98,None),('#3d6f70','wrap','#b9a27a',1.08,'#5a3a22'),('#7d6a3a','tail','#8c3f2c',1.,None),('#6d6a66','wrap','#d8d2c4',1.02,'#3a2a1e'),('#8d4a5a','cap','#5e2b38',.95,None)))]
def surf(az,el,e): return np.stack([HRX[0]*np.sin(az)*np.cos(el)*e,-HRX[1]*np.cos(az)*np.cos(el)*e,HRX[2]*np.sin(el)*e],-1).astype('f4')
from doll2 import HR as HRX
def eyes2(D_,gx,gz,bl,happy=0.,big=1.):
    a=np.tile(np.arange(56)/56*6.2832,11);k=np.repeat(np.arange(11)/10,56);c=min(1,max(0,1-bl))
    for q,e in zip((-1,1),D_['eyes']):
        x=k*np.cos(a);rz=.250*big*max(bl,.075);el=-.075+gz+rz*k*np.sin(a)-.055*c*(1-happy)+happy*c*(.105*(1-x*x)-.03);az=q*.318+gx+.166*big*(1+.10*c)*x
        e.data.vertices.foreach_set('co',surf(az,el,1.006-.006*(k>.95)).ravel());e.data.update()
MU=np.linspace(-1,1,41);MV=np.linspace(0,1,9)
def mkmouth(D_):
    F=np.array([(i*41+j,i*41+j+1,(i+1)*41+j+1,(i+1)*41+j) for i in range(8) for j in range(40)]);m1=plain('#5c1a22',.7,30,.05,.05);m2=plain('#d0707a',.55,30,.05,.05);D_['mouth']=[poly('mouth',np.zeros((369,3)),F,m1,par=D_['h']),poly('tongue',np.zeros((369,3)),F,m2,par=D_['h'])]
def mouth(D_,gx,gz,op=0.,smile=.5,w=.5):
    # op 0..1 opening, smile -1..1, w 0..1 width
    W_=.115+.135*w;cz=-.545+gz*.8;cv=.075*smile;lid=lambda u:cz+cv*u*u;edge=np.sqrt(np.clip(1-MU**2,0,1));o=.017+.205*op
    top=lid(MU)+.012*op*edge;bot=lid(MU)-o*edge**(1-.35*op)
    for i,ob in enumerate(D_['mouth']):
        hi,lo=(top,bot) if i==0 else (bot+(top-bot)*.46*np.exp(-(MU*1.1)**4),bot+(top-bot)*.05);EL=hi[None]*(1-MV[:,None])+lo[None]*MV[:,None];AZ=gx*.9+np.broadcast_to(MU*W_*(1 if i==0 else .80),EL.shape)
        ob.data.vertices.foreach_set('co',surf(AZ,EL,1.005 if i==0 else (1.0085 if op>.18 else .97)).reshape(-1,3).ravel());ob.data.update()
def spring(x):
    # soft overshoot, like a hand-keyed gesture
    x=min(1,max(0,x));return 0. if x<=0 else 1. if x>=1 else 1-math.exp(-6.2*x)*math.cos(7.4*x)
def ges(t,a,b,up=.62,dn=.8): return max(0,spring((t-a)/up)-0)*(1-sm(b,b+dn,t))
_env={}
def voice(n,t,lead=1.,a=0,b=99):
    # loudness of the narration drives the mouth while a character is being quoted
    if n not in _env:
        from scipy.io import wavfile as wf;sr,v=wf.read(f'../render/n{n:02d}.wav');v=(v if v.ndim==1 else v[:,0]).astype(float);h=int(sr*.02);e=np.sqrt(np.array([np.mean(v[i:i+h]**2) for i in range(0,len(v)-h,h)]));e/=np.percentile(e,95);_env[n]=np.convolve(e,[.25,.5,.25],'same')
    e=_env[n];i=(t-lead)/.02
    if t-lead<a or t-lead>b or i<0 or i>len(e)-2: return 0.
    return float(np.clip((e[int(i)]-.10)*1.05,0,1))
def pose(n,q): return np.array({'rest':[.235,.01,.80,.215,-.10,.60, 0,-.4,-1, -q,-.25,0],'raise':[.30,-.04,.83,.35,-.15,1.0, q*.1,-.05,1, 0,-1,.1],
 'chest':[.265,-.09,.79,.13,-.235,.865, -q,.24,.30, 0,1,.05],'offer':[.29,-.05,.80,.33,-.18,.87, q*.25,-.7,.35, 0,-.2,1],
 'fwd':[.255,-.06,.80,.20,-.27,.79, 0,-1,.12, 0,0,1],'knee':[.255,-.05,.80,.21,-.25,.66, 0,-.8,-.45, 0,.1,-1],
 'dua':[.265,-.10,.80,.135,-.30,.90, -q*.05,-.45,.9, 0,.85,.5],'eye':[.30,-.13,.88,.20,-.31,1.12, -q*.6,.1,.8, 0,1,0],
 'bag':[.245,-.06,.80,.12,-.235,.80, -q,.1,.1, 0,1,0],'back':[.235,.05,.80,.22,.06,.60, 0,.3,-1, -q,-.25,0],'front':[.235,-.02,.80,.21,-.20,.62, 0,-.7,-1, -q,-.25,0],
 'clasp':[.262,-.035,.80,.092,-.235,.69, -q*.75,-.12,-.45, 0,1,.25],'lap':[.262,-.04,.80,.092,-.265,.665, -q*.75,-.12,-.35, 0,1,.3],'open':[.285,-.07,.80,.30,-.23,.80, q*.42,-.9,.12, 0,-.12,1],'point':[.285,-.09,.86,.21,-.30,1.02, -q*.1,-.5,.9, -q*.6,-.7,0],
 'sleep':[.255,-.07,.80,.10,-.25,.74, -q,.25,-.1, 0,1,0],'stretch':[.30,-.02,.95,.38,-.06,1.17, q*.5,0,1, 0,-1,0]}[n],float)
class Act:
    n=0
    def __init__(s,o,loc=(0,0,0),rz=0,sit=False,scale=None):
        o=dict(o)
        if scale: o['s']=scale
        doll(o,loc,rz);s.D=DOLLS[-1];s.g=s.D['g'];s.h=s.D['h'];s.s=o.get('s',1);s.ph=Act.n*1.9;Act.n+=1;s.loc=loc;s.rz=rz;s.cache=[None,None];s.lap=None;mkmouth(s.D);s.bag=bool(o.get('bag'))
        if sit: s.mklap()
        s.sit=1. if sit else 0.
    def mklap(s):
        v,f=iso(lambda P:smin(smin(cap(P,(.10,.04,0),(.33,-.19,-.02),.135,.095),cap(P,(-.10,.04,0),(-.33,-.19,-.02),.135,.095),.10),smin(cap(P,(.33,-.19,-.03),(.02,-.31,-.05),.090,.072),cap(P,(-.33,-.19,-.03),(-.02,-.31,-.05),.090,.072),.03),.07),(-.62,-.6,-.3),(.62,.35,.3),80)
        s.lap=poly('lap',v,f,s.D['tm'],par=s.g);s.lap.location=(0,0,.495)
    def at(s,t,loc=None,rz=None,yaw=0,pit=0,roll=0,bl=None,R='rest',L=None,walk=None,lie=0.,sit=None,gx=None,wave=0,sway=1.,op=0.,smile=.55,mw=.45,happy=0.,lean=0.,side=0.,big=1.,sq=0.):
        L=('bag' if s.bag else 'rest') if L is None else L;loc=loc or s.loc;rz=s.rz if rz is None else rz;st=s.sit if sit is None else sit;ph=s.ph;g=s.g
        z=loc[2]-.40*s.s*st*(1-lie)+.27*s.s*lie;rx=-1.5708*lie+(lean+.018*math.sin(t*1.1+ph))*(1-lie)*sway;ry=(side+.022*math.sin(t*.9+ph*2))*(1-lie)*sway;br=1+.008*math.sin(t*2.1*(1-.45*lie)+ph)-sq
        R=pose(R,-1) if isinstance(R,str) else np.array(R,float);L=pose(L,1) if isinstance(L,str) else np.array(L,float)
        if walk is not None:
            w=t*walk+ph;z+=.018*abs(math.sin(w));ry+=.030*math.sin(w);rx+=.03
            for i,f in enumerate(s.D['feet']): f.location=((-1,1)[i]*.105,-.13+.09*math.sin(w+i*3.1416),.05+.035*max(0,math.cos(w+i*3.1416)))
            k=.5+.5*math.sin(w);R=pose('front',-1)*(1-k)+pose('back',-1)*k
            if not s.bag: L=pose('front',1)*k+pose('back',1)*(1-k)
        g.location=(loc[0],loc[1],z);g.rotation_euler=(rx,ry,rz);g.scale=(s.s*(1+sq*.5),s.s*(1+sq*.5),s.s*br)
        if s.lap: k=max(st*(1-lie),.001);s.lap.scale=(k,)*3
        s.h.rotation_euler=(pit+.014*math.sin(t*1.3+ph)*(1-lie),roll+.03*math.sin(t*.8+ph)*(1-lie),yaw*.8)
        if bl is None: bl=1-max(0,1-abs(((t+ph)%3.4)-.11)/.11)
        ex=(yaw*.32 if gx is None else gx);ez=-pit*.32;bl=bl*(1-.93*min(1,happy*1.6));eyes2(s.D,ex,ez,bl,min(1,happy*1.6),big);mouth(s.D,ex,ez,op,smile,mw)
        for j,(v,q) in enumerate(((R,-1),(L,1))):
            v=v.copy()
            if not lie: v[5]+=.004*math.sin(t*2.1+ph)
            if s.cache[j] is None or np.abs(v-s.cache[j]).max()>2e-3: arm(s.D,j,v[:3],v[3:6],v[6:9],v[9:12]);s.cache[j]=v
def blend(a,b,k,q): return pose(a,q)*(1-k)+pose(b,q)*k
def crowd(D,loc,rz,s=1.):
    def cp(o,par):
        n=o.copy();BC.objects.link(n);n.parent=par
        for c in o.children: cp(c,n)
        return n
    n=cp(D['g'],None);n.location=loc;n.rotation_euler=(0,0,rz);n.scale=(s,)*3;return n
class Dog:
    def __init__(s,lying=False):
        s.ly=lying;s.g=empty();m=matte('#d9b48a',.75,.12,.2);e=glow();z=0 if not lying else -.20
        def body(P):
            d=smin(ell(P,(0,-.12,.37),(.125,.17,.15)),ell(P,(0,.14,.365),(.115,.20,.13)),.10);d=smin(d,cap(P,(0,-.22,.42),(0,-.33,.56),.085,.07),.06)
            if lying:
                for q in(-1,1): d=smin(d,ell(P,(q*.12,.20,.30),(.075,.14,.11)),.04);d=smin(d,cap(P,(q*.075,-.20,.27),(q*.085,-.56,.235),.045,.036),.04);d=smin(d,ell(P,(q*.085,-.58,.235),(.042,.06,.034)),.02);d=smin(d,cap(P,(q*.15,.10,.235),(q*.15,-.03,.235),.035,.03),.03)
            return d
        v,f=iso(body,(-.3,-.75,.1),(.3,.5,.8),90);v[:,2]+=z;poly('dog',v,f,m,par=s.g);s.legs=[]
        if not lying:
            for x,y in((-.07,-.17),(.07,-.17),(-.07,.22),(.07,.22)):
                v,f=iso(lambda P:smin(cap(P,(0,0,0),(0,.0,-.29),.052,.036),ell(P,(0,-.025,-.315),(.042,.06,.034)),.03),(-.12,-.15,-.4),(.12,.12,.1),40);l=poly('leg',v,f,m,par=s.g);l.location=(x,y,.345);s.legs.append(l)
        s.h=empty((0,-.33,.60+z),s.g);hd=lambda P:smin(smin(smin(ell(P,(0,0,0),(.135,.13,.12)),ell(P,(0,-.12,-.045),(.068,.095,.055)),.05),ell(np.stack([P[...,0]*.86-P[...,2]*.5,P[...,1],P[...,0]*.5+P[...,2]*.86],-1),(.045,.03,.135),(.045,.024,.062)),.025),ell(np.stack([P[...,0]*.86+P[...,2]*.5,P[...,1],-P[...,0]*.5+P[...,2]*.86],-1),(-.045,.03,.135),(.045,.024,.062)),.025)
        v,f=iso(hd,(-.2,-.3,-.2),(.2,.2,.25),90);poly('dhead',v,f,m,par=s.h);ball((0,-.222,-.022),.02,plain('#2a1c14',.35),(1.2,.8,.85),s.h);s.e=[ball((q*.058,-.108,.028),.03,e,(.80,.42,1.15),s.h) for q in(-1,1)]
        s.t=empty((0,.32,.42+z),s.g);tube('tail',[(0,0,0),(0,.08,.05),(0,.13,.15),(0,.10,.24)] if not lying else [(0,0,-.08),(.08,.08,-.15),(.18,.06,-.17),(.24,-.04,-.17)],[.034,.03,.026,.014],m,s.t,.0,0,na=20,n=30);ball((0,.10,.24) if not lying else (.24,-.04,-.17),.015,m,(1,1,1),s.t)
    def at(s,t,loc,rz=0,yaw=0,pit=0,walk=None,sc=1.,bl=None,wag=1.):
        s.g.location=loc;s.g.rotation_euler=(0,0,rz);s.g.scale=(sc,sc,sc*(1+.012*math.sin(t*2.4)*s.ly));s.h.rotation_euler=(pit+.02*math.sin(t*1.6),.03*math.sin(t*.9),yaw);s.t.rotation_euler=(0,0,.35*wag*math.sin(t*8 if not s.ly else t*1.2))
        if walk:
            s.g.location.z+=.012*abs(math.sin(t*walk))
            for i,l in enumerate(s.legs): l.rotation_euler=(.5*math.sin(t*walk+(0,3.14,3.14,0)[i]),0,0)
        b=(1-max(0,1-abs(((t+1.2)%3.1)-.1)/.1)) if bl is None else bl
        for e in s.e: e.scale=(.80,.42,1.15*max(b,.08))
