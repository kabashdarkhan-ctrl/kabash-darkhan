# nur.py <shot> still <t> [t..]  |  nur.py <shot> part <k> <n>      env: FPS, W, SPP
import sys,os
A=sys.argv[1:];SH=int(A[0]);sys.argv=sys.argv[:1];exec(open('nur_lib.py').read())
import json
import json;DUR={s['n']:s['dur'] for s in json.load(open('ep4/nur_shots.json'))}.get(SH,5.);S5=math.sin;_z=np.load('ep4/stems.npz');_env.update({k:_z[k] for k in _z.files})
WARM=(1,.64,.38);RIM=(1,.66,.40)
def day(elev=7,k=.30,sunp=(-4,-3.2,2.9),e=2.7,fill=26,rim=95): 
    r=world(elev,230,k);r+=(Lt('SUN',sunp,(0,0,1),e,WARM,.06),Lt('AREA',(2.2,-3,2.4),(0,0,1.1),fill,(1,.74,.55),2.2))
    if rim: Lt('AREA',(-1.8,2.6,2.8),(0,0,1.3),rim,RIM,1.4)
    return r
def street(alt=False,lan=True):
    src=STREET
    if alt:
        for a,b in(('#b5402c','#6b4a8c'),('#2f7f86','#c98a2e'),('#d79a34','#3f7d4a')): src=src.replace(a,b)
        random.seed(23)
        for i,cc in enumerate(('#d9cdb8','#b9a68e','#cfb7a0','#a98f7a')): walls[i]=plain(cc,.92,3.,.5,.2,.05)
    exec(src,globals())
    if lan: exec(LANT,globals())
    street_vines()
def cavein(entr=1.25):
    rock=smat('#a88160',.93,1.6,.7,.09,.28)
    def fn(P):
        c=smin(ell(P,(0,-.2,.5),(3.7,4.1,3.1)),cap(P,(.35,3,.75),(.35,9,.75),entr,entr*1.15),.7);n=noise3(P*[1,1,.8],1.7,3,4);return -(c+.34*n+.10*np.abs(noise3(P,.6,8,2)))
    v,f=iso(fn,(-5,-5.2,-.4),(5,6.2,4.4),150);poly('cave',v,f,rock)
    g=smat('#c79c6b',.95,5,.5,.04,.2);field(lambda x,y:.05*noise2(x,y,1.3,4)-.01+.02*np.clip(y-5,0,99),-26,26,-6,46,220,220,g);hills(smat('#a9825f',.95,.6,.6,.3),4,40,110)
    rocks(46,(-3.3,3.3,-2.6,4.6),rock,(.04,.20),avoid=lambda x,y,s:abs(x)<1.75 and -2.3<y<2.1 or SH==11 and abs(x+.1)<1.7 and y>1.2,seed=6);lf=smat('#5b8038',.7,9,.2,.01,.3);tr=smat('#6b4a30',.9,12,.5,.02)
    T=tree(lf,tr,3)
    T.location=(-1.7,11.5,0);clone(T,(2.9,13,0),2,1.15);clone(T,(-4.2,17,0),1,1.3);clone(T,(5.2,20,0),3,1.4)
    grass(160,(-6,7,6.6,18),smat('#7f9a4a',.8,9,.1,.01));vines([(x,4.15+.1*math.sin(x*9),2.25-.55*abs(x-.35)**2) for x in(-.78,-.55,-.30,.0,.72,1.0,1.22,1.46)],(.3,.75) if SH!=11 else (.10,.26),6,(.08,.13));return rock,g,lf
def infill(e=20,col=(1,.72,.5)): Lt('AREA',(-1.1,-2.9,1.75),(0,.6,.7),e,col,1.0);Lt('AREA',(0,-.2,2.75),(0,.3,0),e*.55,(1,.84,.68),1.6);return Lt('AREA',(1.3,-2.7,1.7),(0,.6,.6),e*.5,(.75,.82,1),1.0)
def mound(snow=False,flat=False):
    rk=smat('#a37d5c',.93,1.1,.7,.14,.28,snow);gr=smat('#c9a873',.95,3,.5,.05,.2,snow)
    def fn(P):
        d=smin(smin(ell(P,(0,1.2,0),(4.6,3.4,3.5)),ell(P,(-3.4,1.8,0),(3.2,2.6,2.3)),.8),ell(P,(3.3,2.0,0),(3.4,2.8,2.7)),.8)+.42*noise3(P*[1,1,.75],2.1,3,4)+.10*np.abs(noise3(P,.7,9,2));return smax(d,-(cap(P,(.1,-4.5,.55),(.1,1.6,.6),1.02,.9)+.12*noise3(P,.8,5,2)),.16)
    v,f=iso(fn,(-7.6,-3.4,-.4),(7.6,5.4,4.6),190);mo=poly('mound',v,f,rk)
    if not snow: drape(mo,[-1.25,-1.02,-.80,-.52,-.2,.12,.42,.70,.98,1.22,1.42],lambda x:1.62+.32*math.cos((x-.1)*1.25),(.28,.62),4)
    return rk,gr
GREY='#8d8791'
class Elephant:
    # one original elephant: soft round body, glowing eyes, red saddle cloth, trunk rebuilt every frame
    def __init__(s,sc=1.):
        s.g=empty();s.sc=sc;m=matte(GREY,.85,.10,.25);s.b=empty((0,0,0),s.g)
        def body(P):
            d=smin(ell(P,(0,.35,1.55),(.80,1.10,.78)),ell(P,(0,-.45,1.62),(.72,.70,.74)),.35);return d
        v,f=iso(body,(-1.1,-1.5,.5),(1.1,1.8,2.7),110);poly('ebody',v,f,m,par=s.b)
        s.legs=[]
        for x,y in((-.42,-.50),(.42,-.50),(-.42,.85),(.42,.85)):
            v,f=iso(lambda P:smin(cap(P,(0,0,.03),(0,0,-.39),.262,.235),ell(P,(0,-.03,-.54),(.27,.29,.13)),.10),(-.5,-.5,-.9),(.5,.5,.5),60);v[:,2]=np.maximum(v[:,2],-.61);vu,fu=iso(lambda P:cap(P,(0,0,.1),(0,0,-.56),.30,.264),(-.5,-.5,-1.),(.5,.5,.6),60)
            l=empty((x,y,1.18),s.g);poly('eleg',vu,fu,m,par=l);l2=empty((0,0,-.56),l);poly('eleg2',v,f,m,par=l2);s.legs.append((l,l2,x,y))
            for q in(-1,0,1): ball((q*.12,-.285+.03*abs(q),-.54),.05,plain('#e8dccb',.5),(1,.5,.9),l2)
        s.h=empty((0,-1.05,1.98),s.g)
        def hd(P):
            d=smin(ell(P,(0,0,0),(.60,.56,.60)),ell(P,(0,.02,.34),(.40,.36,.32)),.22);d=smin(d,ell(P,(0,-.42,-.20),(.30,.28,.30)),.22);return d
        v,f=iso(hd,(-.9,-1.,-.9),(.9,.8,.95),100);poly('ehead',v,f,m,par=s.h)
        s.ears=[];pk=matte('#c79a98',.85,.1,.2)
        for q in(-1,1):
            e=empty((q*.50,.06,.10),s.h)
            fn=lambda P,k=1.,dy=0.:smin(ell(P,(q*.40,dy,.05),(.46*k,.075,.50*k)),ell(P,(q*.30,dy,-.28),(.28*k,.065,.34*k)),.12)
            v,f=iso(lambda P:fn(P),(-1.,-.25,-.8),(1.,.25,.8),110);poly('ear',v,f,m,par=e)
            v,f=iso(lambda P:fn(P,.78,-.045),(-1.,-.25,-.8),(1.,.25,.8),90);poly('earin',v,f,pk,par=e);s.ears.append(e)
            tube('tusk',[(q*.27,-.44,-.30),(q*.33,-.62,-.46),(q*.35,-.82,-.46),(q*.33,-.97,-.34)],[.07,.062,.045,.018],plain('#f4ead6',.35),s.h,.0,0,na=20,n=30)
        ge=glow();s.e=[ball((q*.285,-.475,.10),.085,ge,(.80,.42,1.15),s.h) for q in(-1,1)]
        n,k=40,24;s.n,s.k=n,k;F=np.array([(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(n-1) for j in range(k)])
        s.tr=poly('trunk',np.zeros((n*k,3)),F,m,par=s.h);s.tip=ball((0,0,0),.082,m,(1,1,1),s.h);s.tl=empty((0,1.40,1.75),s.g);tube('etail',[(0,0,0),(0,.18,-.30),(0,.20,-.65),(0,.16,-.90)],[.05,.04,.03,.02],m,s.tl,.0,0,na=16,n=24);ball((0,.15,-.95),.065,plain('#4a4048',.9),(.8,.8,1.5),s.tl)
        # saddle cloth wrapped on the back
        red=plain('#a5342c',.85,30,.3);gold=plain('#d9a441',.5,20,.2)
        def cloth(P,o=.045,y=(-.35,.80),z=1.30): d=np.abs(body(P)-.03)-o;return smax(smax(smax(d,y[0]-P[...,1],.03),P[...,1]-y[1],.03),z-P[...,2],.03)
        v,f=iso(lambda P:cloth(P),(-1.1,-.7,.9),(1.1,1.2,2.6),130);poly('cloth',v,f,red,par=s.b)
        for y in((-.40,-.32),(.77,.85)): v,f=iso(lambda P:cloth(P,.06,y),(-1.1,-.7,.9),(1.1,1.2,2.6),130);poly('trim',v,f,gold,par=s.b)
        v,f=iso(lambda P:smax(np.abs(body(P)-.03)-.065,np.abs(P[...,2]-1.32)-.045,.02)+np.maximum(0,np.abs(P[...,1]-.225)-.60)*2,(-1.1,-.7,.9),(1.1,1.2,2.6),130);poly('trim2',v,f,gold,par=s.b)
    def trunk(s,t,curl=0.,side=0.):
        u=np.linspace(0,1,s.n);a=-1.35-.25*u+curl*3.0*u**1.5+.10*np.sin(t*1.4-u*2.5)*u;L=1.55/s.n;y=-.50-np.concatenate([[0],np.cumsum(np.cos(a[1:])*L)]);z=-.16+np.concatenate([[0],np.cumsum(np.sin(a[1:])*L)]);x=(side+.06*math.sin(t*.9))*u**1.5
        r=.205*(1-u)**.9+.075+.006*np.cos(u*95)*(1-u*.5);r=r*np.sqrt(np.clip(u/.07,0,1)*(2-np.clip(u/.07,0,1))+1e-6);th=np.linspace(0,6.2832,s.k,endpoint=False);ty,tz=-np.cos(a),np.sin(a);V=np.zeros((s.n,s.k,3))
        V[...,0]=x[:,None]+r[:,None]*np.cos(th);V[...,1]=y[:,None]+r[:,None]*np.sin(th)*(tz)[:,None]*-1;V[...,2]=z[:,None]+r[:,None]*np.sin(th)*ty[:,None]
        s.tr.data.vertices.foreach_set('co',V.reshape(-1).astype('f4'));s.tr.data.update();s.tr.data.shade_smooth();s.tip.location=(x[-1],y[-1],z[-1])
    def at(s,t,loc,rz=0,walk=0.,kneel=0.,yaw=0.,pit=0.,curl=.15,side=0.,bl=None):
        # walk = phase speed, kneel 0..1: front legs fold forward, back legs too, the body sinks
        w=t*walk;kf=sm(0,.68,kneel);kb=sm(.32,1,kneel);zf=.70*kf;zb=.70*kb;th=math.asin((zf-zb)/1.35);s.g.location=(loc[0],loc[1],loc[2]-(zf-.5*math.sin(th))*s.sc+(.02*abs(math.sin(w)) if walk else 0));s.g.rotation_euler=(th,.015*math.sin(w) if walk else 0,rz);s.g.scale=(s.sc,)*3
        for i,(l,l2,x,y) in enumerate(s.legs):
            ph=(0,3.14,1.57,4.71)[i];p=kf if i<2 else kb;z_=zf if i<2 else zb;al=(1.10 if i<2 else .98)*min(1,p*1.25);H=1.18-z_;lo,hi=0.,1.62
            for _ in range(26):
                be=(lo+hi)/2
                if .56*math.cos(al)+.61*math.cos(be)+.225*math.sin(be)>H: lo=be
                else: hi=be
            be=be if p>.001 else 0.;l.rotation_euler=(-al-th+(.32*math.sin(w+ph) if walk else 0),0,0);l2.rotation_euler=(al+be,0,0);l.location=(x*(1+(.16 if i<2 else .42)*p),y+(.0 if i<2 else .10)*p,1.18)
        s.b.scale=(1,1,1+.010*math.sin(t*1.5));s.h.rotation_euler=(pit+.03*math.sin(t*1.1),.02*math.sin(t*.8),yaw);s.h.location.z=1.98+.02*math.sin(t*1.5)
        for q,e in zip((-1,1),s.ears): e.rotation_euler=(0,0,q*(.42+.22*math.sin(t*1.9+q*.3)))
        b=(1-max(0,1-abs(((t+.7)%3.7)-.1)/.1)) if bl is None else bl
        for e in s.e: e.scale=(.80,.42,1.15*max(b,.08))
        s.trunk(t,curl,side)
def kaaba(loc=(0,0,0),s=1.,rz=.35):
    # plain stone cube of the old days: rough courses of stone, a raised wooden door, no writing
    g=empty(loc);ms=[smat(c,.95,2.2,.7,.04,.22) for c in('#8d7a64','#9b876e','#7f6e5a','#a08d75')];rr=random.Random(2);n=9;h=.5
    for k in range(n):
        for side in range(4):
            x=-1.9
            while x<1.88:
                w=min(rr.uniform(.45,.9),1.9-x);w=w if 1.9-x-w>.25 else 1.9-x;o=boxm((0,0,0),(w-.02,.34,h-.02),ms[rr.randrange(4)],.035);a=side*1.5708;cx=x+w/2;yy=-1.75+rr.uniform(-.02,.02);o.location=(cx*math.cos(a)-yy*math.sin(a),cx*math.sin(a)+yy*math.cos(a),h/2+k*h);o.rotation_euler=(0,0,a);o.parent=g;x+=w
    o=boxm((0,0,n*h-.10),(3.6,3.6,.12),ms[1],.03);o.parent=g;o=boxm((0,0,.02),(4.3,4.3,.16),ms[2],.04);o.parent=g
    for sz,yy,m in(((1.25,.10,2.0),-1.93,plain('#4a2f1c',.8,12,.5)),((1.02,.12,1.78),-1.96,plain('#7a4f2c',.7,10,.6))): o=boxm((.55,yy,2.05),sz,m,.03);o.parent=g
    for q in(-1,1): o=boxm((.55+q*.25,-2.03,2.05),(.03,.03,1.6),plain('#c79a4a',.4),.01);o.parent=g
    g.rotation_euler=(0,0,rz);g.scale=(s,)*3;return g
cam.clip_end=20000
# ---------- people, soldiers, banners, birds, dust
GIRL=dict(tunic='#f2d9c0',cloak='#c4577a',seed=31,s=.68,hat='tail',hatc='#e58fa6',belt='#7a4c2c')
ATA=dict(tunic='#f1e7d6',cloak='#4f6a4a',seed=32,s=1.04,hat='wrap',hatc='#f3ecdd',belt='#6b4527')
KING=dict(tunic='#5a2a5e',cloak='#2b1b3a',seed=33,s=1.10,hat='wrap',hatc='#d9a441',belt='#d9a441')
_steel=None
def soldier(i,loc=(0,0,0),rz=0,spear=True,hold=0):
    global _steel
    if _steel is None:
        _steel=plain('#8f9298',.38,14,.25);nd=_steel.node_tree.nodes['Principled BSDF'] if 'Principled BSDF' in _steel.node_tree.nodes else next(n for n in _steel.node_tree.nodes if n.type=='BSDF_PRINCIPLED');nd.inputs['Metallic'].default_value=.75
    K_=dict(top=1.0,tip=_steel) if hold==1 else dict(top=0) if hold==2 else {};spear=spear and not hold;a=(Grand if hold else Act)(dict(tunic='#6a5140',cloak=('#7a2f26','#6d3a22','#5f2f34')[i%3],seed=40+i,s=(1.05,.99,1.08,1.02)[i%4],hat='cap',hatc='#6f6a62',hat2='#8a857b',belt='#3a2618'),loc,rz,**K_)
    H=HRX*1.13;v,f=iso(lambda P:smax(smax(ell(P,(0,0,.0),H),-ell(P,(0,0,0),HRX*1.07),.01),.40*HRX[2]-P[...,2]+.12*P[...,1]*-1,.02),(-.4,-.4,-.1),(.4,.4,.4),80);poly('helm',v,f,_steel,par=a.h)
    cyl((0,0,H[2]*.95),(0,0,H[2]+.13),.035,_steel,.004,par=a.h);tube('rim',[(math.cos(q)*H[0]*.95,math.sin(q)*H[1]*.95,.40*HRX[2]-.12*math.sin(q)*H[1]*-1+.0) for q in np.linspace(0,6.283,30)],[.017,.017],plain('#c79a4a',.4),a.h,0,0,na=10,n=90)
    if spear: cyl((-.27,-.12,.03),(-.27,-.12,1.75),.016,plain('#6b4527',.7),par=a.g);cyl((-.27,-.12,1.75),(-.27,-.12,1.98),.045,_steel,.003,par=a.g)
    return a
class Banner:
    def __init__(s,loc,col='#8c2f28',h=3.0,w=1.1,par=None,ph=0.):
        s.g=empty(loc,par);s.ph=ph;s.h=h;s.w=w;cyl((0,0,0),(0,0,h),.028,plain('#6b4527',.7),par=s.g);ball((0,0,h+.03),.06,plain('#c79a4a',.35),par=s.g);n,m=30,18;s.u,s.v=np.meshgrid(np.linspace(0,1,n),np.linspace(0,1,m),indexing='ij');ix=np.arange(n*m).reshape(n,m)
        s.o=poly('ban',np.zeros((n*m,3)),np.stack([ix[:-1,:-1],ix[1:,:-1],ix[1:,1:],ix[:-1,1:]],-1).reshape(-1,4),cloth(col,1.4),par=s.g);q=s.o.modifiers.new('t','SOLIDIFY');q.thickness=.012
    def at(s,t,wind=1.):
        u,v=s.u,s.v;a=.10*u*wind;x=u*s.w*(1-.22*np.abs(v-.5)*2*(u>.8));y=a*np.sin(u*6-t*5.5+s.ph+v*1.2);z=s.h-.06-v*.72-.10*u*u+.03*np.sin(u*7-t*5+s.ph)*u;s.o.data.vertices.foreach_set('co',np.stack([x,y,z],-1).reshape(-1,3).astype('f4').ravel());s.o.data.update();s.o.data.shade_smooth()
_bm=[None]
class Bird:
    def __init__(s,sc=1.,src=None):
        s.g=empty();s.sc=sc;s.ph=random.random()*6.3
        if src is None:
            m=plain('#33506e',.7,24,.3);w=plain('#f1e2c8',.8,24,.3);b=plain('#e39a3c',.45);fn=lambda P:smin(smin(ell(P,(0,.02,0),(.135,.23,.125)),ell(P,(0,-.20,.075),(.115,.115,.11)),.07),ell(P,(0,.27,.02),(.06,.13,.03)),.08)
            v,f=iso(fn,(-.25,-.4,-.2),(.25,.5,.3),80);s.p=[poly('bird',v,f,m,par=s.g)];v,f=iso(lambda P:smax(fn(P)-.006,smax(P[...,2]+.02-.25*np.clip(-P[...,1]-.05,0,1),np.abs(P[...,0])-.095,.03),.02),(-.25,-.4,-.2),(.25,.2,.3),80);s.p.append(poly('belly',v,f,w,par=s.g))
            s.p.append(cyl((0,-.295,.07),(0,-.40,.05),.034,b,.004,par=s.g));ge=glow();s.p+=[ball((q*.062,-.285,.115),.026,ge,(.8,.45,1.15),s.g) for q in(-1,1)]
            s.w=[]
            for q in(-1,1):
                n,k=16,9;U,V=np.meshgrid(np.linspace(0,1,n),np.linspace(-1,1,k),indexing='ij');ch=.13*(1-U**2.2)+.012;X=q*U*.52;Y=-.03+.16*U**1.6+V*ch;Z=.10*np.sin(U*2.4)*.5-.10*U**3+.03*(1-V**2)*(1-U);ix=np.arange(n*k).reshape(n,k)
                o=poly('wing',np.column_stack([X.ravel(),Y.ravel(),Z.ravel()]),np.stack([ix[:-1,:-1],ix[1:,:-1],ix[1:,1:],ix[:-1,1:]],-1).reshape(-1,4),m,par=s.g);z=o.modifiers.new('t','SOLIDIFY');z.thickness=.018;o.location=(q*.085,-.02,.05);s.w.append(o)
            v=np.array([(-.03,.30,.02),(.03,.30,.02),(.13,.55,.03),(.0,.47,.03),(-.13,.55,.03)]);o=poly('tail',v,[(0,1,2,3),(0,3,4)],m,smooth=False,par=s.g);z=o.modifiers.new('t','SOLIDIFY');z.thickness=.016;s.p.append(o)
        else:
            s.p=[];s.w=[]
            for o in src.p+src.w:
                n=o.copy();BC.objects.link(n);n.parent=s.g;(s.w if o in src.w else s.p).append(n)
    def at(s,t,loc,rz=0,pit=0,roll=0,fl=1.,sp=11.,fold=0.):
        a=(.15+.62*math.sin(t*sp+s.ph))*fl
        s.g.location=(loc[0],loc[1],loc[2]-.05*s.sc*math.sin(t*sp+s.ph)*fl);s.g.rotation_euler=(pit,roll,rz);s.g.scale=(s.sc,)*3
        for q,w in zip((-1,1),s.w): w.rotation_euler=(.95*fold,-q*a+q*.20*fold,q*1.42*fold);w.scale=(1-.20*fold,)*3
_pm=[]
def puffmat(col='#d8b48a',den=.5):
    m,t,b=nt('puff');tc=N(t,'ShaderNodeTexCoord');L=N(t,'ShaderNodeVectorMath',operation='LENGTH');t.links.new(tc.outputs['Object'],L.inputs[0]);q=N(t,'ShaderNodeMapRange');q.interpolation_type='SMOOTHSTEP';q.inputs['From Min'].default_value=.15;q.inputs['From Max'].default_value=1.;q.inputs['To Min'].default_value=1;q.inputs['To Max'].default_value=0;t.links.new(L.outputs['Value'],q.inputs['Value'])
    oi=N(t,'ShaderNodeObjectInfo');ad=N(t,'ShaderNodeVectorMath',operation='ADD');t.links.new(tc.outputs['Object'],ad.inputs[0]);mu=N(t,'ShaderNodeMath',operation='MULTIPLY');mu.inputs[1].default_value=37.;t.links.new(oi.outputs['Random'],mu.inputs[0]);t.links.new(mu.outputs[0],ad.inputs[1]);n=N(t,'ShaderNodeTexNoise');n.inputs['Scale'].default_value=1.9;n.inputs['Detail'].default_value=4;t.links.new(ad.outputs[0],n.inputs['Vector'])
    r=N(t,'ShaderNodeMapRange');r.inputs['From Min'].default_value=.33;r.inputs['From Max'].default_value=.68;t.links.new(n.outputs[0],r.inputs['Value']);k=N(t,'ShaderNodeMath',operation='MULTIPLY');t.links.new(q.outputs[0],k.inputs[0]);t.links.new(r.outputs[0],k.inputs[1]);k2=N(t,'ShaderNodeMath',operation='MULTIPLY');t.links.new(k.outputs[0],k2.inputs[0]);se=N(t,'ShaderNodeSeparateColor');t.links.new(oi.outputs['Color'],se.inputs[0]);t.links.new(se.outputs[0],k2.inputs[1])
    e=N(t,'ShaderNodeEmission');e.inputs[0].default_value=lin(col)+[1];e.inputs[1].default_value=1.0;tr=N(t,'ShaderNodeBsdfTransparent');mx=N(t,'ShaderNodeMixShader');t.links.new(k2.outputs[0],mx.inputs[0]);t.links.new(tr.outputs[0],mx.inputs[1]);t.links.new(e.outputs[0],mx.inputs[2]);o=next(x for x in t.nodes if x.type=='OUTPUT_MATERIAL');t.links.new(mx.outputs[0],o.inputs[0]);return m
DUSTS=[]
class Dust:
    # soft sheets of dust that always face the camera; opacity travels in the object colour
    def __init__(s,n,col='#d8b48a'):
        m=puffmat(col);s.o=[];DUSTS.append(s)
        for i in range(n): o=poly('puff',np.array([(-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0)],float),[(0,1,2,3)],m);o.visible_shadow=False;o.visible_diffuse=False;o.location=(0,0,-90);s.o.append(o)
    def put(s,i,loc,r,a): o=s.o[i];o.location=loc if a>.01 else (0,0,-90);o.scale=(r,r*.8,r);o.color=(max(0,a),0,0,1);o.rotation_euler=co.rotation_euler
def sandy(seed=4,col='#c49a6c',H=None,amb=.36,sun=(-7,-5,6),e=3.6,elev=8,hc='#a47c5e',hy=42,mx=26,sc=(1,.74,.46)):
    gr=smat(col,.95,1.6,.5,.06,.2);H=H or (lambda x,y:.05*noise2(np.asarray(x,float),np.asarray(y,float),1.7,4));field(H,-60,60,-18,70,280,230,gr);p=poly('far',np.array([(-9000,-9000,-.35),(9000,-9000,-.35),(9000,9000,-.35),(-9000,9000,-.35)],float),[(0,1,2,3)],gr);w=None
    if hy: hills(smat(hc,.95,.4,.6,.4,.25),seed,hy,hy+75,110,mx)
    if amb: w=world(elev,230,amb);Lt('SUN',sun,(0,4,1),e,sc,.05)
    return gr,w
def house(x,y,w,h,rz,i,z=0):
    global WL
    if 'WL' not in globals(): WL=[smat(c,.95,1.2,.4,.04,.15) for c in('#d9bd93','#c7a67a','#e4cda8')];globals()['DK']=plain('#4a2f1c',.85)
    g=empty((x,y,z))
    for l,sz,m in(((0,0,h/2),(w,w,h),WL[i%3]),((0,0,h),(w+.15,w+.15,.2),WL[(i+1)%3]),((0,-w/2,.62),(.62,.10,1.24),DK),((w*.29,-w/2,h*.62),(.34,.10,.42),DK),((-w*.29,-w/2,h*.62),(.34,.10,.42),DK)): o=boxm(l,sz,m,.05);o.parent=g
    if i%4==1: o=boxm((w*.15,0,h+.55),(w*.55,w*.6,.95),WL[(i+2)%3],.05);o.parent=g
    g.rotation_euler=(0,0,rz);return g
def town(cx=0,cy=6,r0=15,r1=30,n=52,z=0,skip=lambda x,y:False,seed=8):
    rd=random.Random(seed);P=[];k=0
    while len(P)<n and k<n*40:
        k+=1;a=rd.uniform(0,6.283);R0=rd.uniform(r0,r1);x,y=cx+math.cos(a)*R0,cy+math.sin(a)*R0
        if skip(x,y) or any(math.hypot(x-q[0],y-q[1])<3.9 for q in P): continue
        P.append((x,y));house(x,y,rd.uniform(2.3,3.4),rd.uniform(1.9,3.1),math.atan2(x-cx,-(y-cy))+3.1416+rd.uniform(-.2,.2),len(P),z)
def temple(loc,s=1.):
    # a tall stepped hall of mud brick with white bands (old Yemeni building style, no dome and no minarets)
    g=empty(loc);br=[smat(c,.92,1.6,.5,.04,.18) for c in('#b0704a','#a5653f','#bb7d54')];wh=plain('#f0e6d2',.8,20,.3);dk=plain('#3a2430',.8);gd=plain('#d9a441',.35,20,.2);ad=lambda o:setattr(o,'parent',g)
    for z,w,h in((.2,10,.4),(.55,8.8,.3)): ad(boxm((0,0,z),(w,w*.7,h),br[1],.06))
    z=.7
    for k,(w,h) in enumerate(((7.4,2.7),(5.4,2.1),(3.5,1.8))):
        d=w*.66;ad(boxm((0,0,z+h/2),(w,d,h),br[k],.07));ad(boxm((0,0,z+h),(w+.22,d+.22,.18),wh,.04));ad(boxm((0,0,z+h*.62),(w+.05,d+.05,.07),wh,.02));n=int(w/.62)
        for i in range(n): ad(boxm((-w/2+w*(i+.5)/n,-d/2+.12,z+h+.22),(.30,.24,.30),wh,.04))
        m=int(w/1.25)
        for i in range(m):
            x=-w/2+w*(i+.5)/m
            if k==0 and abs(x)<1.1: continue
            ad(boxm((x,-d/2-.01,z+h*.36),(.52,.08,.86),wh,.03));ad(boxm((x,-d/2-.04,z+h*.36),(.34,.08,.66),dk,.02))
        z+=h
    ad(boxm((0,-2.48,1.75),(1.75,.12,2.2),wh,.04));ad(boxm((0,-2.53,1.66),(1.35,.12,1.95),plain('#7a4f2c',.7,10,.6),.03))
    for x in(-.32,.32): ad(boxm((x,-2.61,1.66),(.05,.04,1.7),gd,.01))
    for x in(-1.7,1.7): cyl((x,-3.2,.7),(x,-3.2,1.9),.05,gd,par=g);cyl((x,-3.2,1.88),(x,-3.2,2.02),.20,gd,.03,par=g);ball((x,-3.2,2.14),.085,glow((1,.42,.10),2.6),(1,1,1.7),g)
    g.scale=(s,)*3;return g
class Ranks:
    # far rows of soldiers: copies that bob in step
    def __init__(s,base,xs,ys,rz=0,seed=5,skip=lambda x,y:False):
        r=random.Random(seed);s.c=[]
        for y in ys:
            for x in xs:
                if skip(x,y): continue
                b=base[r.randrange(len(base))];g=crowd(b.D,(x+r.uniform(-.12,.12),y+r.uniform(-.12,.12),0),rz+r.uniform(-.06,.06),r.uniform(.96,1.08));s.c.append((g,tuple(g.location),r.uniform(0,.9),tuple(g.rotation_euler)))
    def at(s,t,d=(0,0),bob=1.,w=8.):
        for g,l,p,e in s.c: g.location=(l[0]+d[0],l[1]+d[1],l[2]+.03*bob*abs(math.sin(t*w/2+p)));g.rotation_euler=(0,.03*bob*math.sin(t*w/2+p),e[2])
class Lite: pass
def lite(a,ratio=.10):
    # one light mesh (per material) for a far soldier, so that all copies share the same memory
    bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();inv=a.g.matrix_world.inverted();V=[];F=[];M=[];ms=[];off=0
    def walk_(o):
        for c in o.children: yield c;yield from walk_(c)
    for o in walk_(a.g):
        if o.type!='MESH' or o.name.startswith(('tongue','lap')): continue
        e=o.evaluated_get(dg);me=e.to_mesh();n=len(me.vertices);k=len(me.polygons)
        if not n or not k: e.to_mesh_clear();continue
        tm=bpy.data.meshes.new('t');me2=bpy.data.meshes.new_from_object(e,depsgraph=dg);t=bpy.data.objects.new('t',me2);BC.objects.link(t)
        if n>700: q=t.modifiers.new('d','DECIMATE');q.ratio=max(ratio,min(1.,300/n))
        bpy.context.view_layer.update();d2=bpy.context.evaluated_depsgraph_get();m3=bpy.data.meshes.new_from_object(t.evaluated_get(d2),depsgraph=d2);v=np.empty(len(m3.vertices)*3,'f4');m3.vertices.foreach_get('co',v);T=np.array(inv@o.matrix_world);v=v.reshape(-1,3)@T[:3,:3].T+T[:3,3]
        mt=o.data.materials[0] if len(o.data.materials) else None
        if mt not in ms: ms.append(mt)
        V.append(v);F+= [tuple(off+i for i in p.vertices) for p in m3.polygons];M+=[ms.index(mt)]*len(m3.polygons);off+=len(v);bpy.data.objects.remove(t);e.to_mesh_clear();dg=bpy.context.evaluated_depsgraph_get()
    me=bpy.data.meshes.new('lite');me.from_pydata(np.concatenate(V).tolist(),[],F);[me.materials.append(m) for m in ms];me.polygons.foreach_set('material_index',M);me.shade_smooth();o=bpy.data.objects.new('lite',me);BC.objects.link(o);o.location=(0,0,-60);print('lite',len(me.vertices));L_=Lite();L_.D=dict(g=o);return L_
def base_soldiers(n=3):
    R_=[]
    for i in range(n):
        b=soldier(i,(0,0,-60));b.at(0,(0,0,-60));R_.append(lite(b))
        for c in list(b.g.children_recursive)+[b.g]: bpy.data.objects.remove(c)
        DOLLS.remove(b.D)
    return R_
def cpath(R0,a0,w,c=(0,6)): return Path(lambda t:(c[0]+R0*math.cos(a0+w*t),c[1]+R0*math.sin(a0+w*t)),DUR+1)
def lpath(p,v,T=None): return Path(lambda t:(p[0]+v[0]*t,p[1]+v[1]*t),(T or DUR)+1)
def go(a,P,t,z=0,**k): (x,y),h,w=P(t);a.at(t,(x,y,z),h,walk=w,**k)
kid=lambda *a,**k:Act(GIRL,*a,**k)
# ---------- the grandfather holds his staff in a closed hand; birds carry stones in the beak and claws
SPOSE=np.array([.275,-.02,.79, .262,-.225,.80, 0,-1,0, -1,0,0],float)
class Grand(Act):
    def __init__(s,o,*a,top=.30,tip=None,**k):
        super().__init__(o,*a,**k);sk=s.D['mitt'][0].data.materials[0];s.D['mitt'][0].hide_render=True;wd=plain('#6b4527',.7);s.f=empty((-.262,-.330,.80),s.g)
        def fist(P):
            h=smin(ell(P,(-.040,.022,0),(.034,.052,.056)),cap(P,(-.030,.045,0),(.0,.150,0),.040,.044),.03)
            for i,z in enumerate((.036,.012,-.012,-.035)):
                r=.0165-.001*(i==3);a=[(-.046,-.012,z),(-.026,-.041,z),(.010,-.043,z),(.035,-.020,z-.002)]
                for p,q in zip(a[:-1],a[1:]): h=smin(h,cap(P,p,q,r,r),.008)
            a=[(-.020,.050,.036),(.016,.040,.050),(.040,.012,.046)]
            for p,q in zip(a[:-1],a[1:]): h=smin(h,cap(P,p,q,.018,.016),.010)
            return h
        v,f=iso(fist,(-.10,-.08,-.09),(.08,.21,.09),90);poly('fist',v,f,sk,par=s.f);s.k=empty((0,0,0),s.f);s.top=top or 9
        if top: cyl((0,0,-.80),(0,0,top),.0195 if tip is None else .017,wd,.004,par=s.k)
        if top and tip is None: ball((0,0,top+.015),.034,wd,(1,1,.9),s.k)
        if top and tip: cyl((0,0,top),(0,0,top+.23),.045,tip,.003,par=s.k)
    def at(s,t,*a,**k):
        w=k.get('walk');super().at(t,*a,**k);arm(s.D,0,SPOSE[:3],SPOSE[3:6],SPOSE[6:9],SPOSE[9:12]);s.cache[0]=None
        s.k.rotation_euler=((.10 if s.top<.5 else .035)*math.sin(w[0]*6.2832) if w else 0,0,0)
def stones(B,r=.036):
    # three baked-clay stones: one in the beak, one in each claw; copies of this bird carry them too
    st=smat('#a9502c',.85,9,.8,.02,.3);R_=[]
    for q in((0,-.43,.035),(-.055,-.03,-.185),(.055,-.03,-.185)): R_.append(pebble(r,q,st,B.g))
    for q in(-1,1): B.p.append(cyl((q*.045,.0,-.09),(q*.055,-.03,-.16),.009,plain('#e39a3c',.45),par=B.g))
    B.p+=R_;return R_
def pebble(r,loc,st,par=None):
    if 'PBM' not in globals(): v,f=iso(lambda P:np.linalg.norm(P*[1,1.1,1.2],axis=-1)-.8+.25*noise3(P,1.1,41,2),(-1.2,)*3,(1.2,)*3,24);o=poly('peb',v,f,st);globals()['PBM']=o;o.location=(0,0,-90)
    o=PBM.copy();BC.objects.link(o);o.parent=par;o.scale=(r,)*3;o.location=loc;return o
class Rain:
    # stones falling on the army: (x,y,hit height,time of the hit); a puff of dust where each one lands, a small hop, then it lies still
    def __init__(s,H,r=.07,z0=6.,np_=24,vx=.5,puff=.5):
        st=smat('#a9502c',.85,9,.8,.02,.3);s.H=H;s.z0=z0;s.vx=vx;s.r=r;s.pf=puff;rn=random.Random(12);s.o=[pebble(r*rn.uniform(.8,1.25),(0,0,-90),st) for _ in H];s.n=[(rn.uniform(-.7,.7),rn.uniform(-.8,.1),rn.uniform(0,6)) for _ in H];s.D=Dust(np_,'#f3e0c4')
    def at(s,t):
        T=.95;act=[]
        for o,(x,y,h,ti),(a,b,c) in zip(s.o,s.H,s.n):
            d=t-ti;o.rotation_euler=(c+3*min(d,.4),c*2,0)
            if d<-T: o.location=(0,0,-90)
            elif d<0: k=1+d/T;o.location=(x-s.vx*d*-1*1.,y-.7*d,s.z0+(h-s.z0)*(.35*k+.65*k*k))
            else:
                e=min(d,.42+.25*(h>.5));vz=1.5;z=h+vz*e-5.2*e*e;o.location=(x+a*e,y+b*e,max(s.r*.6,z) if d<.42+.25*(h>.5) else s.r*.6);act.append((d,x,y,h))
        act=[q for q in act if q[0]<1.1 and q[3]<.5];act.sort()
        for i in range(len(s.D.o)):
            if i<len(act): d,x,y,h=act[i];s.D.put(i,(x,y-.05,.10+.28*d),s.pf*(.35+.9*d),.85*math.sin(min(1,(d+.12)/1.18)*3.1416))
            else: s.D.put(i,(0,0,-90),.1,0)
ELS=[]
def elog(el,t,walk):
    if LOGGING[0]: ELS.append((t,walk,tuple(el.g.location)))
exec(open('motion2.py').read())
exec(open('ep3/kit3.py').read())
exec(open('ep3/quad.py').read())
exec(open('ep3/fam.py').read())
HOL=[]
def dunes(seed=4,h=1.6,flat=6.,c=(0,0)): return lambda x,y:(h*(.5+.5*np.sin((np.asarray(x,float)*.10+np.asarray(y,float)*.17)+1.6*noise2(np.asarray(x,float),np.asarray(y,float),16,seed,2)))+.05*noise2(np.asarray(x,float),np.asarray(y,float),1.7,4))*np.clip((np.hypot(np.asarray(x,float)-c[0],np.asarray(y,float)-c[1])-flat)/9,0,1)+.03*noise2(np.asarray(x,float),np.asarray(y,float),1.1,seed+2)
def nightset(k=.85,sun=.75): night(k);Lt('SUN',(-5,-6,9),(0,0,0),sun,(.50,.64,1),.03)
def nsand(H=None,seed=6,hy=60): g=smat('#a08a6e',.95,1.6,.5,.06,.2);field(H or (lambda x,y:.05*noise2(x,y,1.7,4)),-60,60,-18,70,280,230,g);poly('far',np.array([(-9000,-9000,-.35),(9000,-9000,-.35),(9000,9000,-.35),(-9000,9000,-.35)],float),[(0,1,2,3)],g);hills(smat('#7a6a62',.95,.4,.6,.4,.25),seed,hy,hy+70,110,18) if hy else None;return g
def lithouse(loc,s=1.,k=60):
    g=house(loc[0],loc[1],3.4,2.6,0,1,loc[2]);g.scale=(s,)*3;o=boxm((.29*3.4,-1.77,2.6*.62),(.30,.06,.38),emat((1,.62,.24),4.),.01);o.parent=g;Lt('POINT',(loc[0]+.9*s,loc[1]-2.3*s,loc[2]+1.5*s),(0,0,0),k,(1,.58,.25),.15);return g
def room(w=5.6,d=5.,h=2.9,win=(-.75,.75,1.15,2.35),col='#c79a6c',sky=True):
    # plain old room with one window in the back wall
    wl=smat(col,.94,1.3,.5,.04,.18);wallhole(d,-w/2,w/2,h,win,wl,.4) if win else boxm((0,d,h/2),(w,.4,h),wl,.01)
    for q in(-1,1): boxm((q*w/2,d/2-1.5,h/2),(.3,d+3.4,h),wl,.01)
    boxm((0,d/2-1.5,-.06),(w,d+3.4,.12),smat('#a57a52',.9,2.,.4,.03,.2),.01);wd=plain('#5a3a22',.8,10,.5)
    for i in range(6): boxm((0,-2.4+i*1.4,h-.12),(w,.20,.22),wd,.03)
    boxm((0,d/2-1.5,h+.08),(w,d+3.4,.12),wl,.01)
    if win:
        a,b,c,e=win
        for l,s_ in(((a-.05,d-.2,(c+e)/2),(.12,.10,e-c+.2)),((b+.05,d-.2,(c+e)/2),(.12,.10,e-c+.2)),(((a+b)/2,d-.2,e+.05),(b-a+.3,.10,.12)),(((a+b)/2,d-.26,c-.05),(b-a+.4,.26,.10))): boxm(l,s_,wd,.02)
    return wl
_Cu=Curtain
def Curtain(x0,x1,y,z0,z1,col='#c98a5a',ph=0.):
    q=1 if x0>0 else -1;cyl((x0+q*.12,y,z1-.02),(x1*.0,y,z1-.02),.022,plain('#4a2f1c',.6,10,.5));return _Cu(x0,x1,y,z0,z1,col,ph)
def shaft(a,b,r0,r1,k=.35,col=(1,.80,.50)):
    # visible sun ray: soft-edged glowing cone between two points
    m,t,bs=nt('ray');lw=N(t,'ShaderNodeLayerWeight');lw.inputs[0].default_value=.5;q=N(t,'ShaderNodeMath',operation='SUBTRACT');q.inputs[0].default_value=1.;t.links.new(lw.outputs[1],q.inputs[1]);p=N(t,'ShaderNodeMath',operation='POWER');p.inputs[1].default_value=2.2;t.links.new(q.outputs[0],p.inputs[0]);oi=N(t,'ShaderNodeObjectInfo');u=N(t,'ShaderNodeMath',operation='MULTIPLY');t.links.new(p.outputs[0],u.inputs[0]);t.links.new(oi.outputs['Alpha'],u.inputs[1]);v=N(t,'ShaderNodeMath',operation='MULTIPLY');v.inputs[1].default_value=k*.45;t.links.new(u.outputs[0],v.inputs[0])
    e=N(t,'ShaderNodeEmission');e.inputs[0].default_value=[*col,1];t.links.new(v.outputs[0],e.inputs[1]);tr=N(t,'ShaderNodeBsdfTransparent');ad=N(t,'ShaderNodeAddShader');t.links.new(e.outputs[0],ad.inputs[0]);t.links.new(tr.outputs[0],ad.inputs[1]);o_=next(x for x in t.nodes if x.type=='OUTPUT_MATERIAL');t.links.new(ad.outputs[0],o_.inputs[0]);o=cyl(a,b,r0,m,r1);o.modifiers.clear();import bmesh;bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.delete(bm,geom=[f for f in bm.faces if len(f.verts)>4],context='FACES_ONLY');bm.to_mesh(o.data);bm.free();o.visible_shadow=False;o.visible_diffuse=False;return o
def coins(loc,n=20,seed=3):
    m,t,b=nt('silver');b.inputs['Metallic'].default_value=1;b.inputs['Roughness'].default_value=.28;b.inputs['Base Color'].default_value=(.85,.84,.82,1);r=random.Random(seed);g=empty(loc)
    for i in range(n): q=math.sqrt(r.random())*.24;a=r.uniform(0,6.28);o=cyl((0,0,-.007),(0,0,.007),.055,m,n=36,par=g);o.location=(q*math.cos(a),q*math.sin(a)*.7,.008+.014*int(3.2*(1-q/.24)*r.random()+.2));o.rotation_euler=(r.uniform(-.12,.12),r.uniform(-.12,.12),0)
    return g,m
def shirt(par=None):
    # folded plain linen shirt
    g=empty((0,0,0),par);m=cloth('#e9dcc0',1.6)
    for i,(w,d,z,h) in enumerate(((.74,.52,.045,.085),(.72,.50,.12,.075),(.70,.48,.185,.065))):
        v,f=iso(lambda P:np.maximum(np.maximum(np.abs(P[...,0])/(w/2),np.abs(P[...,1])/(d/2)),0)**6+(np.abs(P[...,2])/(h/2))**2.4-1+.12*noise3(P,.16,4+i,2),(-w*.6,-d*.6,-h),(w*.6,d*.6,h),64);o=poly('fold',v,f,m,par=g);o.location=(0,0,z)
    tube('collar',[(-.12,-.235,.20),(-.08,-.10,.232),(0,-.02,.24),(.08,-.10,.232),(.12,-.235,.20)],[.020,.022,.020],m,g,.05,1,na=14,n=40)
    for q in(-1,1): o=tube('slv',[(q*.33,.12,.20),(q*.20,.05,.235),(q*.03,.02-.03*q,.250)],[.055,.052,.045],m,g,.06,2,na=20,n=30);o.scale=(1,1,.94)
    return g
def campfire(dead=True):
    ash=smat('#6f665f',.98,9,.6,.02,.3);ch=plain('#2a211d',.95,12,.8);g=empty();o=lathe('ash',[(0,.62,1),(.05,.45,1),(.08,.2,1),(.085,.01,1)],ash,na=48,nz=20,yr=1,par=g)
    for i in range(6): a=i*1.05;cyl((math.cos(a)*.42,math.sin(a)*.42,.06),(-math.cos(a)*.06,-math.sin(a)*.06,.14),.045,ch,.032,par=g)
    rk=stmats();r=random.Random(3)
    for i in range(12): a=i/12*6.283;o=ball((math.cos(a)*.74,math.sin(a)*.74,.06),r.uniform(.12,.16),rk[i%4],(1.1,.9,.75),g,2);o.rotation_euler=(0,0,r.uniform(0,6))
    return g
def staff(x,y,z,rz=0,lean=.0,h=1.6): g=empty((x,y,z));g.rotation_euler=(lean,0,rz);cyl((0,0,0),(0,0,h),.022,plain('#6b4527',.7,12,.5),.018,par=g);ball((0,0,h),.04,plain('#5a3a22',.7),(1,1,.9),g);return g
def smoke(D,t,loc,n,a=.25,h=1.8,r=.3):
    for i in range(n): q=(t*.22+i/n)%1;D.put(i,(loc[0]+.10*S5(q*7+i)+.25*q,loc[1],loc[2]+h*q),r*(.4+1.3*q),a*math.sin(q*3.1416))
def bedset(loc,rz=0):
    g=empty(loc);g.rotation_euler=(0,0,rz);wd=plain('#6b4527',.75,10,.5);bl=cloth('#e6d3b0',1.5);cv=cloth('#6d8f9a',1.6)
    for x,y in((-.55,-.95),(.55,-.95),(-.55,.95),(.55,.95)): cyl((x,y,0),(x,y,.46),.05,wd,par=g)
    boxm((0,0,.40),(1.2,2.0,.10),wd,.03).parent=g
    for z,w,d,h,m in((.50,1.12,1.9,.14,bl),(.60,1.16,1.25,.09,cv)): o=boxm((0,-.0 if h>.1 else -.33,z),(w,d,h),m,.04);o.parent=g
    v,f=iso(lambda P:ell(P,(0,0,0),(.42,.20,.11))+.02*noise3(P,.2,3,2),(-.5,-.3,-.2),(.5,.3,.2),50);o=poly('pil',v,f,cloth('#f2e8d4',1.4),par=g);o.location=(0,.66,.66);return g
def bg_town(cx,cy,r0,r1,n,skip): town(cx,cy,r0,r1,n,0,skip)
def fieldset(sunp=(-7,-4,5),seed=6,**k): return sandy(seed,sun=sunp,**k)
exec(open('ep4/kit4.py').read())
if A[1]=='steps': Sea.at=lambda s,t:None
SAN='#d8b088'
def beach(y0=2.,near=4.,c=(0,5),amp=.6,slope=.055,hgt=.9,x=60,yb=-16,sand='#c9a873',n=(300,300),**k):
    H=shore(y0=y0,slope=slope,hgt=hgt);gr=smat(sand,.95,3,.5,.05,.2);nx,ny=300,220;field(H,-x,x,yb,y0+20,nx,ny,gr);return H,Sea(c,near,900,n,y0=y0-2.5,amp=amp,H=H,**k),gr
def warm(e=3.4,p=(-7,-5,4.5),col=(1,.70,.44),f=0.,fp=(3,-7,4)):
    Lt('SUN',p,(0,0,0),e,col,.05)
    if f: Lt('AREA',fp,(0,0,1),f,(1,.84,.70),4.)
def crag(loc,s=(1.6,1.1,.7),seed=3,mat=None,flat=.55,n=80):
    v,f=iso(lambda P:smax(ell(P,(0,0,0),s)+.10*noise3(P,.9,seed,3)*min(s),P[...,2]-s[2]*flat,.10),tuple(-q*1.35 for q in s),tuple(q*1.35 for q in s),n);o=poly('crag',v,f,mat or smat('#a07a5a',.95,1.6,.6,.08,.25));o.location=loc;return o
if SH==402:
    PH=hzc('dawn');sky('dawn',k=1.,az=12);SE=Sea((0,2),5.,900,(330,330),amp=.95,deep='#1c4f72',shal='#5fa6ae',**PH);warm(1.5,(3,14,2.4),(1,.56,.30));Lt('AREA',(-6,-9,6),(0,0,1),420,(.70,.72,1),6.);B=Boat();SE.boats=[B];A1=onboat(sailor(sit=True),B);HL=Star((34,200,3.5),36,(1,.55,.25),.9)
    def frame(t): e=t/DUR;B.at(t,-.3+.5*e,3.2+1.2*e,2.75,SE);B.sail(t);SE.at(t);A1.at(t,(0,.95,.40),0.);HL.at(t);camera((-1.0+1.0*e,-10.5+2.2*e,2.7-.3*e),(.0,3,1.0),33,11,(0,3.4,1))
elif SH==403:
    sky('dusk',k=1.25,az=-35);hzall(PALS['dusk'][0][1],1.);sandy(6,H=lambda x,y:.04*noise2(np.asarray(x,float),np.asarray(y,float),1.7,4),amb=0,hy=48,col='#c79c6b',hc='#a47c5e');warm(1.7,(-7,2,3.6),(1,.60,.36));Lt('AREA',(3,-7,4),(0,1,.8),230,(.86,.80,1),4.);[palm((x,y,0),4.5,i,1.15) for i,(x,y) in enumerate(((-5.6,9),(5.2,10),(8,8.4)))]
    NM=mus((-1.95,-.25,1.10),.92,150);C=[Act(o,sit=True) for o in TOWN[:6]+[SON]];A_=[(-.75+.95*i-.12*(i%2),1.15+.10*i,) for i in range(4)]+[(.0,2.35),(1.1,2.55),(2.35,1.95)];[boxm((x,y,.03),(.92,.72,.05),cloth(c,1.6),.02) for (x,y),c in zip(A_,('#7c2f2c','#27506a','#8a6a3a','#5c3f6e','#3f7466','#a8573f','#4a4f63'))]
    def frame(t):
        e=t/DUR;NM.at(t)
        for i,(a,(x,y)) in enumerate(zip(C,A_)):
            rz=math.atan2(-1.95-x,-(-.25-y))*.72;q=ges(t,3.3,6.0) if i==1 else 0;nd=.13*max(0,S5((t-6.4-.12*i)*3.4))*(sm(6.4,6.8,t)-sm(8.0,8.6,t))
            a.at(t,(x,y,.06),rz,yaw=.10*S5(t*.6+i*2),pit=.02+nd,smile=.35,op=.45*q*abs(S5(t*7)),R=blend('knee','open',q,-1),L='knee')
        camera((-.45+.5*e,-5.3+.35*e,1.75-.1*e),(.02,1.2,.75),34,7,(.4,1.3,.7))
elif SH==404:
    H=lambda x,y:np.where(1,1.25-np.hypot(np.asarray(x,float)*1.0-.10*(np.asarray(y,float)-9)+.9*np.sin(np.asarray(y,float)*.33),np.minimum(np.asarray(y,float)-9.,0)*1.05)*.52*np.clip(9./np.maximum(np.asarray(y,float),4.),.25,1.6)+.16*noise2(np.asarray(x,float),np.asarray(y,float),2.6,5,3),0)
    TWO[0]='#1c4a86';world(16,230,.46);warm(3.8,(-7,-3,6));gr=smat('#c9a873',.95,3,.5,.05,.2);field(H,-22,22,2,60,260,260,gr);bd=lambda X,Y:1.1*np.sin(Y*.23+.4)+.45*np.sin(Y*.71)+.35*noise2(X,Y,3.,7,3)
    SE=Sea((0,-1),9.,900,(330,330),amp=.55,H=H,deep='#3aa39a',shal='#9fdcc4',two=lambda X,Y:np.clip((X-bd(X,Y))/.9*.5+.5,0,1));rocks(44,(-7,7,5,24),smat('#a07a5a',.95),(.15,.7),H,avoid=lambda x,y,s:float(H(x,y))<.0,seed=6);rocks(16,(-2.2,2.2,1.5,8),smat('#8d7058',.95),(.15,.5),lambda x,y:-.12,seed=9);grass(140,(-5,5,11,26),smat('#7f9a4a',.8,9,.1,.01),H,lambda x,y,s:float(H(x,y))<.7,h=.35)
    JF=lambda t,X,Y,Z,fo:(Z+.05*np.exp(-((X-bd(X,Y))/.35)**2)*np.sin(Y*2.2+t*1.6),np.maximum(fo,(.80+.15*np.sin(Y*1.3+t*.8))*np.exp(-((X-bd(X,Y)-.10*np.sin(Y*1.9+t*.7))/.22)**2)*(Y<8)));SE.dents=[JF];B0=Bird(1.);BI=[B0]+[Bird(.9,B0) for _ in range(3)]
    def frame(t):
        e=t/DUR;SE.at(t);[b.at(t,(-4+1.6*i+1.1*t,1.5+.8*(i%2)+.5*i,5.2+.2*S5(t+i)),1.6+.1*i,roll=.1) for i,b in enumerate(BI)];camera((.8-1.2*e,-11.5+2.6*e,9.5+.8*e),(.0,4.0+.6*e,0),31,16,(0,2,0))
elif SH==405:
    world(10,230,.40);warm(3.7,(-7,-4,5));H,SE,gr=beach(y0=.9,near=1.5,c=(.6,3.0),amp=.42,slope=.12,hgt=.55,n=(330,330));rk=smat('#a07a5a',.95,1.6,.6,.08,.25);crag((-.55,1.15,.30),(1.45,.95,.72),3,rk,.5);crag((-2.6,2.0,.15),(1.0,.8,.6),5,rk,.6);crag((3.3,1.2,.0),(.9,.7,.5),6,rk,.6);rocks(16,(-5,5,-1.2,1.6),rk,(.05,.22),H,avoid=lambda x,y,s:abs(x)<1.7);BK=basket(.27,.20);BK.location=(-.62,1.05,.655);BK.rotation_euler=(.0,.10,.6);cl=cloth('#e6d3b0',1.6);v,f=iso(lambda P:np.maximum(np.abs(P[...,0])/.17,np.abs(P[...,1])/.17)**4+(np.abs(P[...,2])/.03)**2-1+.25*noise3(P,.12,4,2),(-.24,-.24,-.07),(.24,.24,.07),60);poly('nap',v,f,cl,par=BK).location=(.03,.02,.165)
    FI=Fish(.46);DR=Drops(34);T0,T1=2.5,3.35;P0=Vector((-.60,1.05,.88));PM=Vector((.02,1.45,1.28));P1=Vector((.62,2.05,.02));V2=Vector((.42,.62,0)).normalized()
    def dent(t,X,Y,Z,fo):
        d=t-T1
        if d<0: return Z,fo
        L_=1.15*d*(1-.05*d);a=(X-P1.x)*V2.x+(Y-P1.y)*V2.y;b=-(X-P1.x)*V2.y+(Y-P1.y)*V2.x;w=.11+.012*np.maximum(a,0);k=1/(1+np.exp(-(a+.08)/.05))/(1+np.exp((a-L_)/.07));g=np.exp(-(b/w)**2)*k;r=np.exp(-((np.abs(b)-w*1.45)/(w*.38))**2)*k;return Z*(1-.7*g)-.115*g+.030*r,np.maximum(fo,.50*r)
    SE.dents=[dent,ripple((P1.x,P1.y),T1,.05)]
    def frame(t):
        e=t/DUR;SE.at(t);u=(t-T0)/(T1-T0);w=max(0,S5((t-.9)*9))*(sm(.9,1.1,t)-sm(1.9,2.1,t))
        if u<0: FI.at(t,(-.62,1.05,.855+.03*w),.55,pit=.05,roll=.25*S5(t*13)*(sm(.9,1.1,t)*(1-sm(1.9,2.1,t))),wag=.25+.9*sm(.9,1.3,t))
        elif u<1: p=P0*(1-u)**2+PM*2*u*(1-u)+P1*u*u;FI.at(t,p,2.5,pit=-.75+1.65*u,wag=1.1,sp=16)
        else: d=1.15*(t-T1);p=P1+V2*d;FI.at(t,(p.x,p.y,-.085),math.atan2(V2.x,-V2.y),pit=.0,wag=.9,sp=10)
        for q in BK.children: pass
        BK.rotation_euler=(.02*w,.10+.05*w,.6);splash(DR,t,T1,(P1.x,P1.y,.02),3,1.15);k=sm(2.3,4.2,t);camera((1.05+.45*k,-1.75+.45*k,1.42+.38*k),(-.42+1.10*k,1.25+1.15*k,.78-.66*k),40-3*k,4.5,(-.6+1.2*k,1.05+1.0*k,.8-.7*k))
elif SH in(406,407,408,414,417,422):
    NM,NK=mus((0,0,-9)),khi((0,0,-9))
    if SH==406:
        PH=hzc('dusk',.8);sky('dusk',k=.80,az=20,glow_=.55);hzall(PALS['dusk'][0][1],1.1);H,SE,gr=beach(y0=2.6,near=4.,c=(0,5),amp=.5,deep='#1d4866',shal='#6fb0ac',**PH);warm(1.25,(5,10,3.),(1,.55,.32));Lt('AREA',(-3,-7,4),(0,1,.8),190,(.74,.76,1),4.);rk=smat('#a07a5a',.95,1.6,.6,.08,.25);crag((1.75,2.0,.45),(1.55,1.0,1.15),3,rk,.75);crag((3.3,2.7,.3),(1.1,.9,1.6),5,rk,.8);crag((.35,2.5,.25),(.6,.5,.35),7,rk,.6);rocks(22,(-7,7,-2,2.6),rk,(.05,.28),H,avoid=lambda x,y,s:abs(x)<3. and y<1.4);BK=basket(.24,.19);BK.location=(.33,2.45,.40);GS=Sway(60,(-6,6,-.4,2.0),H,lambda x,y:abs(x-.1)<2.2 and y<1.6,h=.42)
        def frame(t): e=t/DUR;SE.at(t);GS.at(t);k=sm(.0,4.6,t);NK.at(t,(1.55,.75,1.45),r=.86);NM.at(t,(-4.3+3.25*k,.35+.25*k,1.40+.05*S5(t*2)),r=.80);camera((-.6+.5*e,-5.4+.5*e,1.75),(.1,1.2,1.30),34,8,(.2,1.0,1.2))
    elif SH==407:
        sky('dusk',k=1.15,az=-25);hzall(PALS['dusk'][0][1],1.);H=lambda x,y:.07*noise2(np.asarray(x,float),np.asarray(y,float),2.2,4)+.35*np.exp(-((np.asarray(y,float)-3.2)/2.2)**2);gr=smat('#8f9a5e',.95,3,.5,.05,.22);field(H,-60,60,-16,60,260,200,gr);hills(smat('#a47c5e',.95,.4,.6,.4,.25),6,38,105,110,24);warm(1.4,(-7,6,3.2),(1,.56,.32));Lt('AREA',(2,-7,4),(0,1,.8),170,(.76,.78,1),4.);T=tree(smat('#5f8a3c',.7,4,.2,.02,.3),smat('#6b4a30'),4);T.location=(3.9,5.2,.3);GS=Sway(620,(-6.5,6.5,-1.7,7.5),H,lambda x,y:abs(x)<1.75 and -.6<y<1.1,h=.62);flowers(46,(-5,5,-1.4,4),('#f3d06a','#ffffff'),H,lambda x,y,s:abs(x)<1.7 and y<1.2,h=(.18,.36))
        def frame(t): e=t/DUR;GS.at(t,1.1);NM.at(t,(-.80,.45,1.10),r=.80);NK.at(t,(.80,.45,1.16),r=.86,a=.92+.08*S5(t*2.2));camera((-.5+1.0*e,-4.7+.35*e,1.20),(0,.9,1.12),35,5,(0,.4,1.1))
    elif SH==408:
        PH=hzc('dusk',.8);sky('dusk',k=.80,az=14,glow_=.6);hzall(PALS['dusk'][0][1],1.1);H,SE,gr=beach(y0=2.4,near=5.,c=(0,5),amp=.62,deep='#1d4866',shal='#6fb0ac',**PH);warm(1.35,(4,12,3.),(1,.55,.32));Lt('AREA',(-3,-8,5),(0,1,.8),230,(.74,.76,1),5.);rk=smat('#a07a5a',.95,1.6,.6,.08,.25);rocks(34,(-11,11,-3,3.2),rk,(.06,.42),H,avoid=lambda x,y,s:-.7<y<1.9);GS=Sway(150,(-10,10,-2.6,-.9),H,h=.5);HL=Star((48,200,3.),34,(1,.50,.22),.8)
        def frame(t): e=t/DUR;SE.at(t);GS.at(t);HL.at(t);x=-2.6+5.0*e;NM.at(t,(x-.85,.75,1.10+.05*S5(t*2.)),r=.76);NK.at(t,(x+.85,.90,1.16+.05*S5(t*2.+1)),r=.82);camera((-1.3+2.8*e,-6.2,1.9),(-1.5+3.4*e,1.6,1.05),34,9,(x,.8,1.1))
    elif SH==414:
        sky('dusk',k=1.15,az=30);hzall(PALS['dusk'][0][1],1.);H=lambda x,y:.10*noise2(np.asarray(x,float),np.asarray(y,float),1.5,4)+.9*np.clip((np.abs(np.asarray(x,float)-.5*np.sin(np.asarray(y,float)*.35))-2.4)/3.,0,1)**1.5;sandy(8,H=H,amb=0,col='#b08d6e',hy=36,hc='#a47c5e');warm(1.4,(6,7,3.2),(1,.56,.32));Lt('AREA',(-2,-7,4),(0,1,.8),190,(.76,.78,1),4.);rk=smat('#a07a5a',.95,1.6,.6,.08,.25);rocks(120,(-6,6,-3,14),rk,(.04,.42),H,avoid=lambda x,y,s:abs(x-.5*math.sin(y*.35))<1.75 and s>.07,seed=5);crag((-4.4,5.6,.7),(1.5,1.3,2.0),3,rk,.8);crag((4.6,7,.7),(1.7,1.4,2.4),5,rk,.8)
        def frame(t): e=t/DUR;NM.at(t,(-1.30-.10*e,.7+.3*e,1.05),r=.78);NK.at(t,(1.30+.10*e,1.7+.3*e,1.16),r=.82);camera((.3-.3*e,-4.8+.3*e,1.65),(.0,1.6,1.0),34,7,(0,1.0,1))
    elif SH==417:
        PH=hzc('dusk',.85);sky('dusk',k=.85,az=0,glow_=.8);hzall(PALS['dusk'][0][1],1.2);H,SE,gr=beach(y0=2.6,near=5.,c=(0,6),amp=.5,deep='#22486a',shal='#7ab0ac',**PH);warm(1.9,(0,14,2.2),(1,.50,.26));Lt('AREA',(-2,-8,5),(0,1,.8),150,(.74,.74,1),5.);SU=ball((0,300,17),11,emat((1,.42,.13),4.),(1,1,1),None,4);SU.visible_shadow=False;HL=Star((0,302,17),70,(1,.45,.18),1.0);rocks(22,(-9,9,-2,3.),smat('#8d6a50',.95),(.06,.4),H,avoid=lambda x,y,s:abs(x)<2.6);GS=Sway(70,(-7,7,-1.4,1.2),H,lambda x,y:abs(x)<2.4,h=.5)
        def frame(t): e=t/DUR;SE.at(t);GS.at(t);HL.at(t);SU.location.z=16-9*e;HL.loc.z=16-9*e;NM.at(t,(-1.55,.9,1.10),r=.80);NK.at(t,(1.55,.9,1.16),r=.84);camera((0,-5.6+.5*e,1.55),(0,2,1.35),32,9,(0,1,1.1))
    else:
        bg,mx=sky('dawn','morn',.80,az=0,glow_=.7);hzall(PALS['dawn'][0][1],1.);H,SE,gr=beach(y0=2.2,near=5.,c=(0,6),amp=.55,deep='#24567a',shal='#7fbdb2',**hzc('dawn',.80));warm(1.6,(0,14,2.6),(1,.58,.32));F_=Lt('AREA',(-2,-8,5),(0,1,.8),190,(.80,.78,1),5.);HL=Star((0,300,4),44,(1,.62,.32),1.);rocks(20,(-9,9,-2,2.6),smat('#a07a5a',.95),(.06,.4),H,avoid=lambda x,y,s:abs(x)<2.4);GS=Sway(70,(-7,7,-1.4,1.),H,lambda x,y:abs(x)<2.2,h=.5);B0=Bird(1.);BI=[B0]+[Bird(.9,B0) for _ in range(4)]
        def frame(t):
            e=t/DUR;mx.default_value=sm(2.,DUR,t);SE.at(t);GS.at(t);HL.at(t,a=.6+.7*sm(4.5,DUR-.6,t));k=sm(2.0,DUR-.8,t);d=k**1.6;NM.at(t,(-1.35,.8,1.10),r=.80);NK.at(t,(1.35*(1-k),.9+120*d,1.18+3.2*k),r=.86*(1+26*d),a=1-.80*sm(.70,1,k));[b.at(t,(-22+3.*i+2.2*t,48+3*i,9+1.2*(i%2)+.4*S5(t+i)),1.6) for i,b in enumerate(BI)];camera((0,-5.6-.5*e,1.55+.25*e),(0,2,1.45+.10*e),32,9,(0,1+4*k,1.2))
elif SH in(409,412,425,427,418):
    if SH==409:
        world(9,230,.42);warm(3.6,(-6,-5,5));H,SE,gr=beach(y0=1.5,near=3.,c=(0,3.5),amp=.38,slope=.10,hgt=.55);B=Boat();SE.boats=[B];BK=bucket(B.g);BK.location=(.18,-1.6,.17);K=sailor();U=Act(SON);wd=plain('#5a3a22',.8,10,.5);cyl((1.75,.35,-.3),(1.72,.33,.98),.075,wd,.068);RL=RopeLine(40,.017,8);[tube('knot',[(1.735+.088*math.cos(a),.34+.088*math.sin(a),.70+.022*k+.004*a) for a in np.linspace(0,6.2832,20)],[.017,.017],ROPE(),None,0,0,na=8,n=50) for k in(0,1.6)];rocks(14,(-7,7,-1.5,2.2),smat('#a07a5a',.95),(.05,.3),H,avoid=lambda x,y,s:abs(x)<2.6);NM=mus((-2.6,-1.6,1.15),.72,40);NK=khi((-3.2,-.9,1.2),.72,40)
        def frame(t):
            e=t/DUR;B.at(t,-.1,3.15,1.35,SE,dz=-.22,k=.6);B.sail(t,.0);SE.at(t);g=ges(t,.45,2.7);K.at(t,(-.35,.30,float(H(-.35,.3))),-.32,yaw=-.15,pit=-.02,op=vo(SH,t,'K',.45,2.9),smile=.8,happy=.5*sm(2.6,3.,t),R=blend('rest','open',g,-1),L=blend('rest','point' if 0 else 'offer',g*.0,1));w=.5+.5*S5(t*4.2)
            U.at(t,(1.22,.42,float(H(1.2,.4))),1.45,yaw=.15,pit=.22,smile=.65,R=np.array([.275,-.10,.83,.115,-.335,.80+.03*w,.2,-1,.1,.6,-.1,-.4]),L=np.array([.275,-.10,.83,.115,-.36+.03*w,.86-.03*w,-.2,-1,.1,-.6,-.1,-.4]),lean=.06);bpy.context.view_layer.update();h1=U.D['mitt'][0].matrix_world.translation;h2=U.D['mitt'][1].matrix_world.translation;bw=B.g.matrix_world@Vector((0,-2.62,1.0));RL.put([(1.70,.30,.72),tuple(h1+Vector((.03,0,-.02))),tuple(h2+Vector((.03,.02,-.01))),(1.15,.55,.50),(.9,1.0,.32)]+sag((.9,1.0,.32),tuple(bw),.06,8)[1:]);NM.at(t);NK.at(t);camera((.35-.35*e,-4.6+.35*e,1.6),(.35,.9,1.02),37,7,(.1,.4,1))
    elif SH==412:
        world(9,230,.42);warm(3.6,(-6,-6,5),f=60);H=shore(y0=-14.5,slope=.12,hgt=.7);H2=lambda x,y:H(x,-np.asarray(y,float)-3.);gr=smat('#c9a873',.95,3,.5,.05,.2);field(H2,-60,60,2,50,220,160,gr);hills(smat('#a47c5e',.95,.4,.6,.4,.25),6,60,130,110,20);[house(x,y,3.,2.3,r_,i,.55) for i,(x,y,r_) in enumerate(((-9,26,.2),(-4.6,28,-.1),(6,27,-.2),(10.4,25,.1)))];[palm((x,y,.6),4.4,i,1.1) for i,(x,y) in enumerate(((-6.8,24),(2,26),(8.2,23.4)))]
        SE=Sea((0,0),3.5,900,(320,320),amp=.50,H=H2);B=Boat(mast=False,hole=1);SE.boats=[B];B.pl.hide_render=True;WT=ply('bilge',[tuple(B.sec(np.array([u]),np.array([0.]))[0]*[0,1,0]+[q*(B.wat(u,.205)-.006),0,.205]) for q,U_ in((1,np.linspace(-.72,.72,24)),(-1,np.linspace(.72,-.72,24))) for u in U_],plain('#4d96a6',.06,3,.15),.004,B.g);K=onboat(sailor(),B);U=onboat(Act(SON),B);BK=[bucket(),bucket()];DW=[ball((0,0,0),1.,plain('#a5d4dc',.05,4,.0),(1,1,1),None,3) for _ in range(2)];DR=[Drops(16),Drops(16)]
        def frame(t):
            e=t/DUR;B.at(t,-.35+.55*e,.0+.25*e,1.85,SE,dz=-.32);SE.at(t)
            for i,(a,b,p,rz,s_) in enumerate(((K,BK[0],(.0,.72,.15),.55-1.85,-1),(U,BK[1],(.0,-.72,.15),-.55-1.85,1))):
                T_=1.9;c=(t+.95*i)/T_;q=c%1;tk=(ges(t,.25,2.1,.4,.4) if i else ges(t,2.7,5.2,.4,.4));d=sm(.0,.24,q)-sm(.30,.55,q);th=sm(.52,.70,q)-sm(.86,1.,q);h=.80-.27*d+.08*th;R,L=hold2(h,-.33-.10*th,.150);side=.85*th*(-1 if i==0 else 1)
                a.at(t,p,rz+side,yaw=-.35*side*0+(.55 if i else -.5)*tk*(1-d),pit=.20*d-.05*tk,lean=.30*d+.04,sq=.05*d,op=vo(SH,t,'U' if i else 'K',.3 if i else 2.7,2.3 if i else 5.1),smile=-.35,R=R,L=L,sway=.5);bpy.context.view_layer.update();h1=a.D['mitt'][0].matrix_world.translation;h2=a.D['mitt'][1].matrix_world.translation;f=a.g.matrix_world.to_3x3()@Vector((0,-1,0));f.normalize();c_=(h1+h2)/2+f*.035;up=Vector((0,0,1));tl=1.15*th-.35*d*0;x_=(h2-h1).normalized();z_=(up*math.cos(tl)+f*math.sin(tl)).normalized();y_=z_.cross(x_).normalized();x_=y_.cross(z_);M=Matrix((x_,y_,z_)).transposed().to_4x4();b.matrix_world=Matrix.Translation(c_-z_*.13)@M@Matrix.Scale(.84,4)
                full=.32<q<.64;lv=c_-z_*.13+z_*.235*.84;DW[i].matrix_world=Matrix.Translation(lv)@M@Matrix.Diagonal((.145,.145,.02,1)) if full else Matrix.Translation((0,0,-90));c0=math.floor(c)*T_-.95*i+.62*T_;splash(DR[i],t,c0,tuple(c_+f*.22+Vector((0,0,.02))),int(c)+i*7,.75,.0)
            camera((-.5+.5*e,-5.6+.4*e,2.0-.1*e),(-.05,.2,1.0),36,8,(0,0,1))
    elif SH==425:
        world(8,230,.42);warm(3.8,(-6,-6,4.6),f=70);H,SE,gr=beach(y0=1.9,near=4.,c=(0,5),amp=.42,slope=.09,hgt=.6);B=Boat(patch=True);hull_patch(B);SE.boats=[B];K=sailor();U=Act(SON);B.g.name='bt';RL=RopeLine(20,.013,8);rocks(16,(-8,8,-2,2.4),smat('#a07a5a',.95),(.05,.3),H,avoid=lambda x,y,s:abs(x)<3.4);B0=Bird(1.);BI=[B0]+[Bird(.9,B0) for _ in range(3)]
        def frame(t):
            e=t/DUR;zb=float(H(.2,1.9));B.at(t,.2,2.1,-1.95,None,dz=zb+.14,roll=-.14);k=sm(.5,3.9,t);B.sail(t,k,.35+.65*k);SE.at(t);pl=S5(t*5.2)*(1-sm(3.7,4.1,t));z0=float(H(-.9,.45));R=np.array([.28,-.10,.95,.10,-.30,1.16+.12*pl,.2,-.4,.8,.7,0,0]);L=np.array([.28,-.10,.93,.10,-.31,1.10-.12*pl,-.2,-.4,.8,-.7,0,0]);h=sm(4.0,4.7,t);K.at(t,(-1.35,.95,z0),1.85-1.45*h,pit=-.20*(1-h),smile=.75,happy=.6*sm(4.4,5.,t),R=R*(1-h)+pose('rest',-1)*h,L=L*(1-h)+pose('chest',1)*h,lean=-.05*(1-h));bpy.context.view_layer.update();yd=B.g.matrix_world@Vector((0,-.36,3.35))
            if t<4.0: a=K.D['mitt'][0].matrix_world.translation;b=K.D['mitt'][1].matrix_world.translation;hi,lo=(a,b) if a.z>b.z else (b,a);RL.put([tuple(yd),tuple(hi),tuple(lo),(lo.x+.05,lo.y-.05,z0+.45),(lo.x+.15,lo.y-.10,z0+.03),(lo.x+.4,lo.y-.2,z0+.02)])
            else: q=B.g.matrix_world@Vector((.80,.4,.92));RL.put([tuple(yd),tuple(q),tuple(q+Vector((0,-.1,-.3)))])
            U.at(t,(1.65,.80,float(H(1.65,.8))),-1.95+1.6*sm(4.1,4.8,t),pit=-.22*(1-h),smile=.75,happy=.6*sm(4.5,5.,t),R=blend('rest','raise',ges(t,4.5,9),-1),L='rest');[b.at(t,(-7+1.5*i+1.0*t,14+i,6.0+.3*(i%2)+.3*S5(t+i)),1.6) for i,b in enumerate(BI)];camera((-1.0+.6*e,-5.7+.2*e,1.70),(.10,1.8,1.62),32,9,(0,1.5,1.2))
    elif SH==427:
        PH=hzc('dusk',1.0);sky('dusk',k=1.0,az=8,glow_=.9);SE=Sea((0,4),5.,900,(330,330),amp=.85,deep='#24507a',shal='#7ab0b4',**PH);warm(1.9,(2,14,2.2),(1,.50,.26));Lt('AREA',(-4,-9,6),(0,2,1),420,(.78,.76,1),6.);SU=ball((42,300,19),12,emat((1,.42,.13),4.),(1,1,1),None,4);SU.visible_shadow=False;HL=Star((42,302,19),75,(1,.45,.18),1.);B=Boat();hull_patch(B);SE.boats=[B];K=onboat(sailor(),B);U=onboat(Act(SON),B);B0=Bird(1.);BI=[B0]+[Bird(.9,B0) for _ in range(4)]
        def frame(t):
            e=t/DUR;B.at(t,-.8+1.4*e,1.2+13*e,2.95,SE);B.sail(t);SE.at(t);HL.at(t);W=ges(t,5.6,8.6);wv=pose('raise',1)+np.array([0,0,0,.09*S5(t*7),0,0]+[0]*6);K.at(t,(-.05,1.05,.15),0.,smile=.7);U.at(t,(.10,-1.15,.15),0+3.14*0,smile=.7,happy=.5*W,L=pose('rest',1)*(1-W)+wv*W);[b.at(t,(-14+2.*i+1.4*t,30+2*i,8.5+.8*(i%2)+.3*S5(t+i)),1.6) for i,b in enumerate(BI)];camera((.2,-8.6-.6*e,2.3+.7*e),(.6,3,1.45+.2*e),33,10,(0,1.5+12*e,1.2))
    else:
        PH=hzc('dusk',1.);sky('dusk',k=1.0,az=10,glow_=.9);hzall(PALS['dusk'][0][1],1.1);H,SE,gr=beach(y0=1.2,near=6.,c=(0,8),amp=.55,deep='#1f4664',shal='#6fa9a8',**PH);warm(1.7,(-5,10,3.),(1,.52,.30));Lt('AREA',(-3,-8,5),(0,2,1),300,(.76,.76,1),5.);KS=Boat(L=2.6,W=.80,D=.95,cols=('#3a2a2c','#322428','#433033','#2c2024'),sail='#3b2a44',stripe='#7a2f26');KS.g.scale=(4.2,)*3;BN=[Banner((0,2.5,1.2),'#7a2f26',1.0,.55,KS.g,1.),Banner((0,-.27,3.5),'#7a2f26',.75,.50,KS.g,0.)];B1,B2=Boat(),Boat(cols=('#94643a','#7a5230','#a5703f','#86592f'),stripe='#b5583f');SE.boats=[KS,B1,B2];ho=empty((0,0,0),KS.g);ho.scale=(1/4.2,)*3;SO=[]
        for i,(x,y) in enumerate(((.0,-1.75),(-.42,-1.1),(.42,-1.1),(-.5,.9),(.5,.9))): a=soldier(i);a.g.parent=ho;SO.append((a,(x*4.2,y*4.2,.62*4.2)))
        wd=plain('#5a3a22',.8,10,.5);[cyl((x,.6,-.3),(x,.6,.85),.07,wd,.06) for x in(-1.7,2.0)];RL=[RopeLine(24,.016,8) for _ in range(2)]
        def frame(t):
            e=t/DUR;KS.at(t,-5.2+4.4*e,52-10*e,.62,SE,dz=-1.15,k=.35);KS.sail(t);[b.at(t) for b in BN];B1.at(t,-2.1,2.75,.25,SE,dz=-.22,k=.7);B2.at(t,2.4,3.0,-.35,SE,dz=-.22,k=.7);B1.sail(t,0);B2.sail(t,0);SE.at(t);[a.at(t,p,0,R='rest',L='rest') for a,p in SO]
            for r_,b,x in((RL[0],B1,-1.7),(RL[1],B2,2.0)): p=b.g.matrix_world@Vector((0,-2.62,.95));r_.put([(x,.6,.72)]+sag((x,.6,.70),tuple(p),.08,8)[1:])
            camera((-.4+.6*e,-6.3+.5*e,2.1),(-.1,6,2.35),33,11,(0,10,1.5))
elif SH in(410,430,424):
    world(9,230,.44) if SH!=424 else world(10,230,.42);warm(3.7,(-6,-5,5))
    if SH==410:
        SE=Sea((.2,.2),1.8,900,(330,330),amp=.42);B=Boat(mast=False);SE.boats=[B];SP=Sparrow(.27);DR=Drops(20);NM=mus((0,0,-9));NK=khi((0,0,-9));Q0=Vector((-3.2,-1.6,2.4));W0=Vector((.95,-1.75,.03));SE.dents=[ripple((W0.x,W0.y-.05),3.62,.030,.6)]
        def frame(t):
            e=t/DUR;B.at(t,-.6,.6,1.15,SE,dz=-.24,k=.8);z=B.g.matrix_world;E_=z@Vector((-.74,-.95,.985)) if 0 else z@Vector(tuple(B.sec(np.array([-.42]),np.array([1.]))[0]*np.array([-1,1,1])))+Vector((0,0,.125));E_=Vector(E_);SE.at(t);w=W0.copy();w.z=float(SE.h(W0.x,W0.y,t))+.155
            if t<1.7: u=t/1.7;v=sm(0,1,u);p=Q0.lerp(E_,v)+Vector((0,0,.35*S5(v*3.1416)));fl=1-sm(1.5,1.72,t);dr=False;rz=math.atan2(E_.x-Q0.x,-(E_.y-Q0.y));pt=-.35*fl;bd=0
            elif t<2.75: p=E_;fl=0;dr=False;rz=1.35;pt=0;bd=.12*max(0,S5((t-1.7)*6));
            elif t<3.55: v=sm(2.75,3.55,t);p=E_.lerp(w,v)+Vector((0,0,.45*S5(v*3.1416)));fl=sm(2.75,2.85,t);dr=False;rz=1.35+.0*v;pt=.25*v;bd=.55*v
            elif t<3.95: p=w;fl=1;dr=t>3.7;rz=1.35;pt=.25;bd=.55+.12*S5((t-3.55)*8)
            elif t<4.95: v=sm(3.95,4.95,t);p=w.lerp(E_,v)+Vector((0,0,.40*S5(v*3.1416)));fl=1-sm(4.8,4.97,t);dr=True;rz=1.35+3.1*(sm(0,.35,v)-sm(.75,1,v));pt=-.15*fl;bd=.55*(1-sm(3.95,4.3,t))
            else: p=E_;fl=0;dr=True;rz=1.35-.35*sm(5.,5.4,t);pt=0;bd=0
            SP.at(t,p,rz,yaw=(.5*(1 if int(t*2.2)%2 else -.4)*(1-fl) if t<5 else .2),bend=bd,fly=fl,pitch=pt,drop=dr);splash(DR,t,3.62,tuple(w+Vector((.0,0,-.14))),4,.42);k=sm(2.5,3.7,t)*(1-sm(4.1,5.0,t));camera((1.30-.2*e,-3.75+.15*e,.98-.10*k),(.02+.62*k,-.55-.45*k,.92-.58*k),46,5,(E_.x*(1-k)+w.x*k,E_.y*(1-k)+w.y*k,.7))
    elif SH==430:
        SE=Sea((0,8),7.,900,(300,300),amp=.55,z=-.75);v=np.linspace(-1,1,30);tube('gun',[(q*3.,.0+.30*q*q*.3,-.055+.03*q*q) for q in v],[.055,.055],plain('#5a3a22',.72,10,.55),None,0,0,na=20,n=120);[boxm((0,.03+.0*i,-.17-.15*i),(6.4,.05,.145),plain(c,.7,9,.55),.012) for i,c in enumerate(('#2f7f86','#8a5a34','#966540','#7a4d2b','#8a5a34'))];SP=Sparrow(.34);D1=ball((0,0,-90),.0068,plain('#bfe4ee',.03,4,.0),(1,1,1.3));TF=6.6
        def frame(t):
            e=t/DUR;SE.at(t);yw=key(t,[(0,.35),(1.2,.35),(1.35,-.25),(2.6,-.25),(2.8,.10),(4.4,.10),(4.55,.45),(5.6,.45),(5.8,.0)]);SP.at(t,(.0,0,.115),.72,yaw=float(yw),pit=-.05+.10*sm(5.9,6.3,t),bend=.10*sm(5.9,6.4,t),open_=0,drop=t<TF);bpy.context.view_layer.update();p=SP.drop.matrix_world.translation;d=max(0,t-TF);D1.location=(p.x,p.y,p.z-.2*d-3.2*d*d) if t>=TF else (0,0,-90);k=sm(0,DUR,t);camera((.62-.42*k,-1.22-.10*k,.40+.02*k),(.05+.06*k,0,.185),50-4*k,2.6+1.2*k,tuple(SP.h.matrix_world.translation))
    else:
        H,SE,gr=beach(y0=.6,near=2.2,c=(.4,3.),amp=.55,slope=.12,hgt=.45);rk=smat('#a07a5a',.95,1.6,.6,.08,.25);cr=crag((-.45,.55,.05),(1.0,.75,.72),3,rk,.62);crag((-2.4,1.5,.0),(1.2,.9,.6),5,rk,.6);crag((2.8,2.2,-.1),(.8,.7,.5),6,rk,.6);rocks(10,(-4,4,-1.,.9),rk,(.05,.2),H,avoid=lambda x,y,s:abs(x+.4)<1.3);SP=Sparrow(.34);bpy.context.view_layer.update();h_=cr.ray_cast(Vector((.15,-.15,5)),Vector((0,0,-1)));zr=h_[1].z+cr.location.z;TF=4.0
        def frame(t):
            e=t/DUR;SE.at(t);yw=float(key(t,[(0,.2),(.9,.2),(1.05,-.55),(2.0,-.55),(2.15,.35),(3.1,.35),(3.3,0)]));u=max(0,t-TF);p0=Vector((-.30,.40,zr+.116));fl=sm(TF-.02,TF+.12,t);p=p0+Vector((1.1*u,2.6*u,.55*u+.20*S5(min(u,1)*3.14)));SP.at(t,p,1.9+.75*sm(3.3,3.7,t),yaw=yw,bend=.35*(sm(3.55,3.85,t)-sm(4.,4.12,t)),fly=fl,pitch=-.30*fl);camera((.55-.35*e,-1.55+.05*e,zr+.50),(.10,1.0,zr+.12),38,5,tuple(p0))
elif SH==411:
    world(9,230,.36);warm(2.6,(-6,-3,6));SE=Sea((0,0),3.,900,(300,300),amp=.30);B=Boat(mast=False,hole=1);SE.boats=[B];NK=khi((.9,.35,1.25),.62,60);WT=[];BK=bucket(B.g);BK.location=(-.12,1.45,.16);cp=B.pc.copy();DR=Drops(14,.012)
    wm=plain('#5fa9b4',.05,3,.12);us=np.linspace(-.80,.80,40);W_=poly('bilge',np.zeros((40*9,3)),[(i*9+j,(i+1)*9+j,(i+1)*9+j+1,i*9+j+1) for i in range(39) for j in range(8)],wm,par=B.g);sp_=lathe('spr',[(0,.13,1),(.03,.085,1),(.075,.045,1),(.10,.006,1)],wm,na=40,nz=24,yr=1,par=B.g)
    def frame(t):
        e=t/DUR;B.at(t,0,0,0.,SE,dz=-.24,k=.6);SE.at(t);k=sm(1.0,2.5,t);k2=sm(2.4,3.6,t);B.pl.location=cp+Vector((-.10*k+-.42*k2,-.02*k+.10*k2,.34*k-.13*k2));B.pl.rotation_euler=(.10*k,-.55*k+.35*k2,.55*k2+.05*S5(t*2)*k);f=sm(1.5,DUR+1.5,t);zl=.035+.165*f;R_=sm(1.4,5.2,t)
        P=[]
        for u in us:
            r_=.95*R_;w=B.wat(u,zl)-.004 if B.keel(u)<zl-.002 else 0.;q=np.linspace(-1,1,9)
            x=q*w;y=np.full(9,u*B.L);d=np.hypot(x-cp.x,y-cp.y);z=zl+.006*np.sin(x*9+t*3)+.005*np.sin(y*7-t*2.6)+.018*np.exp(-(d/.16)**2)*np.sin(t*9)*k-(.12*np.clip((d-1.9*R_)/.15,0,1));P.append(np.stack([x,y,z],1))
        fs(W_,np.concatenate(P));W_.data.shade_smooth();W_.hide_render=t<1.4;sp_.location=(cp.x,cp.y,zl-.03);sp_.scale=(1+.08*S5(t*11),1+.08*S5(t*9+1),max(.02,k*(1+.25*S5(t*8.3))));sp_.hide_render=k<.05
        NK.at(t,B.g.matrix_world@Vector((.72,.55,1.22)),a=.75+.35*(sm(.6,1.4,t)-sm(3.2,4.4,t)),r=.62);camera((-.95+.25*e,-2.15+.30*e,2.25-.25*e),(cp.x*.75,.02,.12),36,5,tuple(cp+Vector((0,0,-.1))))
elif SH==413:
    H=lambda x,y:.05*noise2(np.asarray(x,float),np.asarray(y,float),1.7,4);bg,_=world(9,230,.40);gr=smat('#a9a070',.95,3,.5,.05,.22);field(H,-60,60,-16,70,280,230,gr);pa=smat('#d0aa7c',.95,2.2,.4,.04,.16);yy=np.linspace(-5,60,130);poly('path',np.concatenate([np.stack([.9*np.sin(yy*.22)+q*(.72+.10*np.sin(yy*1.3+q)),yy,[float(H(.9*math.sin(a*.22)+q*.72,a))+.045-.075*abs(q) for a in yy]],1) for q in(-1,0,1)]),[(i+130*j,i+130*(j+1),i+1+130*(j+1),i+1+130*j) for i in range(129) for j in(0,1)],pa);hills(smat('#a47c5e',.95,.4,.6,.4,.25),6,46,120,110,22);SU=Lt('SUN',(-7,-3,4.4),(0,0,0),3.7,(1,.72,.46),.05);[house(x,y,3.1,2.4,r_,i) for i,(x,y,r_) in enumerate(((-6.4,14,.35),(6.6,15.5,-.3),(-9.6,20,.2),(3.4,23,-.1),(10,22,-.4)))];T=tree(smat('#5f8a3c',.7,4,.2,.02,.3),smat('#6b4a30'),4);T.location=(3.6,6.4,0);clone(T,(-4.6,8.6,0),2,.9);GS=Sway(230,(-7,7,-1.8,9),H,lambda x,y:abs(x-.9*math.sin(y*.22))<1.25,h=.42);toycart((-.18,.1,float(H(-.18,.1))+.040),.65).scale=(1.5,)*3;rocks(30,(-7,7,-2,9),smat('#b8a486',.95),(.04,.15),H,avoid=lambda x,y,s:abs(x-.9*math.sin(y*.22))<.9,seed=4);LV=[]
    def frame(t):
        e=t/DUR;k=sm(2.6,5.6,t);SU.data.energy=3.7*(1-.86*k);SU.data.angle=.05+.5*k;bg.inputs[1].default_value=.40-.14*k;[q.inputs[1].__setattr__('default_value',.72-.24*k) for q in HZ];GS.at(t,.9+.7*k);camera((.75-.55*e,-3.3+.75*e,1.15-.18*e),(-.05,1.0+.2*e,.42),36,4.2,(-.15,.1,.2))
elif SH==415:
    sky('dusk',k=1.2,az=-40);hzall(PALS['dusk'][0][1],1.);wl=[smat(c,.95,1.4,.4,.04,.16) for c in('#d9bd93','#c7a67a','#dcb98a')];gr=smat('#b8946a',.95,2.2,.5,.05,.2);field(lambda x,y:.025*noise2(x,y,1.2,4),-30,30,-9,30,160,140,gr);warm(1.9,(-5,-6,4.2),(1,.62,.38));Lt('AREA',(2,-6,4),(0,3,1),190,(.82,.80,1),4.);DO=[];wd=plain('#5a3a22',.8,10,.5)
    for i,(x,h,yy) in enumerate(((-3.25,3.0,3.9),(0,3.6,3.7),(3.25,2.8,3.9))):
        wallhole(yy,x-1.62,x+1.62,h,(x-.58,x+.58,0,2.15),wl[i],.34);boxm((x,yy,h+.07),(3.36,.5,.16),wl[(i+1)%3],.03);boxm((x,yy-.20,2.22),(1.5,.12,.16),wd,.02);boxm((x+1.05,yy-.19,1.75),(.42,.06,.50),plain('#3a2418',.9),.01);[boxm((x+1.05+q,yy-.23,1.75),(.03,.03,.5),wd,.004) for q in(-.1,0,.1)];boxm((x,yy+2.4,1.5),(3.2,.1,3.),plain('#a87a4a',.95),.01);boxm((x,yy+1.3,-.0),(3.2,2.4,.04),plain('#8a6a48',.95),.005);boxm((x,yy+1.3,2.9),(3.2,2.5,.05),wd,.01);Lt('POINT',(x-.3,yy+1.1,1.9),(0,0,0),26,(1,.62,.30),.2);[cyl((x-1.3+.65*k,yy-.35,h-.25),(x-1.3+.65*k,yy+.1,h-.25),.05,wd) for k in range(5)];DO.append(pdoor((x-.58,yy+.10,0),1.16,2.13))
    P_=[Act(TOWN[i]) for i in(0,3,2)];X_=[(-3.12,4.38),(.12,4.18),(3.35,4.38)];NM=mus((-1.05,-.2,1.0),.50,34);NK=khi((-.05,-.45,1.05),.52,34);pt=lathe('pt',[(0,.16,1),(.1,.26,1),(.35,.32,1),(.55,.20,1),(.62,.14,1),(.68,.18,1)],plain('#a8552f',.7,14,.35),na=64,nz=50,yr=1,thick=.015);pt.location=(1.35,3.3,0)
    def frame(t):
        e=t/DUR;NM.at(t,(-1.85+.25*e,.9,1.0));NK.at(t,(-1.05+.25*e,.75,1.05))
        for i,(a,(x,y),d) in enumerate(zip(P_,X_,DO)): T0=.35+1.35*i;s_=sm(T0,T0+.25,t)*(1-sm(T0+.95,T0+1.2,t));k=sm(T0+.8,T0+1.45,t);c=sm(T0+1.15,T0+2.0,t);a.at(t,(x,y+.55*k,.02),(-.25,.0,.25)[i]*-1*(1-k)+2.6*k*(1 if i!=2 else -1),yaw=.42*S5((t-T0)*7.5)*s_,pit=.04,smile=-.45,R=blend('rest','fwd',.7*s_,-1),L='rest');d.rotation_euler=(0,0,1.62*(1-c))
        camera((-.3+.6*e,-5.7+.35*e,1.65),(.05,3.6,1.35),33,8,(0,3.6,1.2))
elif SH in(416,421,433,426):
    if SH==416: sky('dusk',k=1.2,az=30);hzall(PALS['dusk'][0][1],1.);amb=0
    H=lambda x,y:.045*noise2(np.asarray(x,float),np.asarray(y,float),1.7,4)*np.clip(np.abs(np.asarray(y,float)-2.)*1.2,.1,1);gr=smat('#b3a273' if SH!=416 else '#b8946a',.95,3,.5,.05,.2);field(H,-60,60,-16,70,260,220,gr);hills(smat('#a47c5e',.95,.4,.6,.4,.25),6,46,120,110,22);[house(x,y,3.1,2.4,r_,i) for i,(x,y,r_) in enumerate(((-7.2,11,.3),(-3.1,13.5,.05),(4.2,13,-.1),(8.2,11,-.35)))];WA=Wall(-2.1,2.1,2.15,2.1);WS=[Wall(-6.6,-2.1,1.35,2.1,0,5),Wall(2.1,6.6,1.45,2.1,0,7)];[w.at(0,1) for w in WS]
    rocks(26,(-7,7,-1.5,1.7),smat('#b8a486',.95),(.04,.16),H,avoid=lambda x,y,s:abs(x)<2.2 and y<1.4,seed=4);lf=smat('#5f8a3c',.7,4,.2,.02,.3);tr=smat('#6b4a30')
    if SH==416:
        warm(1.5,(-6,-5,4.),(1,.58,.34));Lt('AREA',(3,-7,4),(0,2,1),200,(.80,.80,1),4.);NM=mus((0,0,-9),.74,40);NK=khi((0,0,-9),.9,150);D=Dust(14,'#c9b49a');T=tree(lf,tr,4);T.location=(5.2,4.6,0);GS=Sway(90,(-6.5,6.5,-.8,1.9),H,lambda x,y:abs(x)<2.4,h=.4)
        def frame(t):
            e=t/DUR;k=sm(2.6,7.0,t);WA.at(t,k);GS.at(t);NK.at(t,(1.55-3.0*sm(2.4,7.0,t),.62,1.15+.35*S5(sm(2.4,7.,t)*3.14)),r=.88+.12*S5(k*3.14),a=.85+.45*S5(k*3.1416));NM.at(t,(-3.0,-.15,1.05),r=.70)
            for i in range(14): q=(t*.55+i*.37)%1;D.put(i,(-2+4.*((i*.618)%1),1.75,.15+.5*q),.35+.5*q,.30*S5(k*3.1416)*S5(q*3.1416))
            camera((1.2-1.1*e,-5.3+.4*e,1.55),(-.15,2.0,1.12),34,8,(0,1.9,1.1))
    else:
        old=SH!=421;world(10,230,.42);warm(3.6,(-6,-5,5),f=50);WA.at(0,1);T=tree(lf,tr,4);T.location=(3.55,3.5,0);T.scale=((.62,)*3 if not old else (1.30,)*3);GS=Sway(110 if not old else 170,(-6.5,6.5,-.9,1.9),H,lambda x,y:abs(x)<2.2 and y<1.75,h=.34 if not old else .45);flowers(26,(-5,5,.9,1.8),('#f3d06a','#e58fa6'),H,lambda x,y,s:abs(x)<1.3,h=(.12,.28))
        g_=lambda o,s,**k:dict(o,s=s,**k)
        if SH==421:
            C1,C2=Act(BOYA),Act(BOYB);BL=ball((0,0,.11),.11,plain('#c4577a',.6,20,.2),(1,1,1),None,3);BL2=tube('bn',[(.112*math.cos(a),.112*math.sin(a),0) for a in np.linspace(0,6.2832,24)],[.012,.012],plain('#f3d06a',.6),BL,0,0,na=8,n=60);T1=[.35,1.75,3.15,4.55]
            def frame(t):
                e=t/DUR;i=int(max(0,(t-.35)//1.4));u=((t-.35)%1.4)/1.4 if t>.35 else 0;a,b=(-1.0,.95) if i%2==0 else (.95,-1.0);x=a+(b-a)*sm(0,.80,u) if t>.35 else -1.0;BL.location=(x,.62,.115+.10*abs(S5(u*9.4))*(1-u));BL.rotation_euler=(0,x/.11,.5)
                for A_,sx,own in((C1,-1.42,0),(C2,1.38,1)): kk=max([math.exp(-((t-q)/.16)**2) for j,q in enumerate(T1) if j%2==own]);h,sq=hop(t,(1.45,2.85)[own] if own==0 else 1.5+1.4*own*.0,2,.42,.07);A_.at(t,(sx,.72,h),(1.12 if own==0 else -1.12),yaw=(-.25,.25)[own],pit=.12-.1*kk,smile=.85,happy=.75*(.5+.5*S5(t*1.7+own)),op=.35*max(0,S5(t*3+own*2)),lean=.12*kk,sq=sq,R=blend('open','raise',.5+.5*S5(t*2.6+own),-1),L=blend('open','raise',.5+.5*S5(t*2.3+1+own),1))
                camera((-.7+.8*e,-4.4+.3*e,1.35),(.0,1.4,.85),36,7,(0,.7,.6))
        else:
            C1,C2=Act(g_(BOYA,1.05)),Act(g_(BOYB,.98))
            def frame(t):
                e=t/DUR
                if SH==433:
                    k=ges(t,.7,3.6);C1.at(t,(-.48,1.0,0),.42-1.0*0,yaw=.18-.5*sm(.3,1.,t)*0,pit=-.02,smile=.65,happy=.4*sm(2.6,3.2,t),R=blend('rest','open',k,-1),L='rest');C2.at(t,(.52,1.02,0),-.42,yaw=-.12,pit=.04+.10*max(0,S5((t-1.4)*4))*(1.2<t<3),smile=.65,happy=.4*sm(2.8,3.4,t),L=blend('rest','chest',sm(1.2,1.9,t),1));camera((-.5+.7*e,-4.7+.5*e,1.5),(.1,1.6,1.12),36,7,(0,1.0,1.1))
                else:
                    a=np.array([.33,.06,.93,.47,.03,1.0,.3,-.55,-.7,0,-.5,-.7]);C1.at(t,(-.36,.95,0),.10,yaw=.16,smile=.7,happy=.5*sm(2.2,2.8,t),roll=-.03,L=pose('rest',1)*(1-sm(.3,1.1,t))+a*sm(.3,1.1,t),R='rest');C2.at(t,(.36,.93,0),-.10,yaw=-.16,smile=.7,happy=.5*sm(2.4,3.0,t),roll=.04,L='rest',R=blend('rest','chest',sm(.9,1.6,t),-1));camera((.45-.5*e,-4.2+.4*e,1.45),(.0,1.5,1.12),38,7,(0,.95,1.1))
elif SH in(431,419,423):
    world(9,230,.42);warm(3.6,(-6,-6,5),f=60);H,SE,gr=beach(y0=2.6 if SH!=423 else 2.2,near=4.,c=(0,5.5),amp=.45,slope=.09,hgt=.6);rocks(18,(-9,9,-2,2.8),smat('#a07a5a',.95),(.05,.3),H,avoid=lambda x,y,s:abs(x)<3.6);B=Boat(hole=SH!=423);B.g.name='bt'
    if SH!=423: B.pl.hide_render=True
    else: hull_patch(B)
    if SH==431:
        KS=Boat(L=2.6,W=.80,D=.95,cols=('#3a2a2c','#322428','#433033','#2c2024'),sail='#3b2a44',stripe='#7a2f26');KS.g.scale=(4.2,)*3;SE.boats=[KS];S1,S2=soldier(0),soldier(1);P2=Path(lambda t:(1.30+.95*max(0,t-2.75-.0)-.0,.55-.10*max(0,t-2.75)),DUR+2,stride=1.0);P1=Path(lambda t:(-1.05+.95*max(0,t-3.0),.50-.10*max(0,t-3.0)),DUR+2,stride=1.0)
        def frame(t):
            e=t/DUR;B.at(t,.1,2.0,-1.62,None,dz=float(H(.1,2.0))+.22,roll=-.46);B.sail(t,0);KS.at(t,8,46,.9,SE,dz=-1.15,k=.3);KS.sail(t);SE.at(t);l=sm(.2,.9,t)*(1-sm(1.5,2.0,t));w=ges(t,1.75,2.7,.35,.35);(x,y),h,wk=P1(t);r0=.80;tr=sm(2.7,3.15,t);S1.at(t,(x,y,float(H(x,y))),r0*(1-tr)+1.67*tr,walk=wk if wk[2]>.03 else None,pit=.22*l,lean=.16*l,yaw=.62*l*(1-w)+.1*w,smile=-.4,L=blend('rest','raise',w,1)+np.array([0,0,0,.10*S5(t*10)*w,0,0]+[0]*6) if wk[2]<.03 else None);(x,y),h,wk=P2(t);tr=sm(2.4,2.9,t);S2.at(t,(x,y,float(H(x,y))),-1.45*(1-tr)-4.61*tr,walk=wk if wk[2]>.03 else None,pit=.20*l,lean=.12*l,yaw=.55*S5((t-1.6)*8)*(sm(1.5,1.7,t)-sm(2.2,2.4,t)),smile=-.4);camera((-1.6+.7*e,-4.6+.3*e,1.75),(.2,1.4,.95),35,7,(.1,1.2,.8))
    elif SH==419:
        K,U=sailor(),Act(SON);S1,S2=soldier(0),soldier(1);PS=[rpath((1.55,1.15),(.72,-.06),.95),rpath((2.45,.85),(.72,-.06),.95)]
        def frame(t):
            e=t/DUR;B.at(t,-.2,2.3,-1.70,None,dz=float(H(-.2,2.3))+.18,roll=-.36);B.sail(t,0);SE.at(t);[a.at(t,(P(t)[0][0],P(t)[0][1],float(H(*P(t)[0]))),P(t)[1],walk=P(t)[2]) for a,P in zip((S1,S2),PS)];h=sm(5.7,6.5,t);j,sq=hop(t,.55,2,.44,.05);g=ges(t,.4,2.4);zu=float(H(.5,.3))
            U.at(t,(.62-.24*h,.30,zu+j),-1.05+.92*h,yaw=-.30+.15*h,smile=.8,happy=.7*h,op=vo(SH,t,'U',.3,2.7),sq=sq,R=blend('rest','open',g,-1)*(1-h)+pose('rest',-1)*h,L=blend('rest','raise',g,1)*(1-h)+pose('chest',1)*h,roll=.05*h);a=np.array([.33,.06,.92,.47,.03,.97,.3,-.55,-.7,0,-.5,-.7]);g2=ges(t,3.1,5.2);K.at(t,(-.62+.26*h,.34,zu),1.0-.86*h,yaw=.25-.10*h,smile=.6+.2*h,happy=.7*h,op=vo(SH,t,'K',3.05,5.8),R=blend('rest','chest',sm(1.0,1.8,t),-1),L=blend('rest','open',g2,1)*(1-h)+a*h,roll=-.04*h);camera((.35-.35*e,-4.1+.45*sm(4.8,6.6,t),1.5),(.10,.9,1.10),38,6,(0,.35,1.1))
    else:
        K,U=sailor(sit=True),Act(SON,sit=True);boxm((-.05,.50,.22),(2.5,.50,.30),plain('#8a6a48',.9,8,.5),.12);SE.boats=[]
        def frame(t): e=t/DUR;B.at(t,1.9,2.3,-1.2,None,dz=float(H(1.9,2.3))+.12,roll=-.24);B.sail(t,0);SE.at(t);k=ges(t,.6,2.9);U.at(t,(.55,.40,.28),-.34,yaw=-.10,pit=-.04,smile=.6,roll=-.13*sm(.5,1.1,t),R=blend('knee','chest',k,-1),L='knee');K.at(t,(-.55,.40,.28),.34,yaw=.10,pit=.05,smile=.65,L=blend('knee','open',k,1),R='knee');camera((.0,-3.9+.4*e,1.45),(.05,.9,1.02),37,6,(0,.4,1))
elif SH in(420,432):
    bg,mx=sky('night','dawn',1.1,az=25)
    if SH==420:
        H=dunes(5,.8,9.,(0,4));gr=smat('#b3a273',.95,3,.5,.05,.2);field(H,-60,60,-16,70,260,220,gr);hills(smat('#a47c5e',.95,.4,.6,.4,.25),6,46,120,110,22);hs=lithouse((.4,6,0),1.15,90);house(-6.6,12,3.,2.3,.3,0);house(7.2,13,3.1,2.4,-.3,2);T=tree(smat('#5f8a3c',.7,4,.2,.02,.3),smat('#6b4a30'),4);T.location=(-3.3,6.2,0);GS=Sway(120,(-6,6,-.5,4.2),H,lambda x,y:abs(x)<1.,h=.4);ML=Lt('SUN',(-5,-6,9),(0,0,0),.9,(.55,.66,1),.03);DL=Lt('SUN',(6,12,3.2),(0,0,0),0,(1,.56,.32),.05);SA=Lt('AREA',(-3,-7,4),(0,3,1),120,(.72,.74,1),4.)
        def frame(t): e=t/DUR;k=sm(1.2,DUR+.6,t);mx.default_value=k;c=np.array((.10,.09,.24))*(1-k)+np.array(PALS['dawn'][0][1])*k;hzall(tuple(c),.45+.5*k);DL.data.energy=1.5*k;SA.data.energy=120+120*k;GS.at(t,.7);camera((-2.2+1.0*e,-5.2+1.5*e,1.7),(.5,6,1.65),34,9,(.4,5,1.2))
    else:
        room(win=(-.95,.95,1.05,2.40));cu=[Curtain(-1.40,-.50,4.50,.45,2.55,'#c98a5a'),Curtain(1.40,.50,4.50,.45,2.55,'#c98a5a',1.4)];carpet(0,2.6,3.0,2.0);CR,CB=cradle((-.15,2.75,.03),.95);bd=plain('#6b4527',.75,10,.5);boxm((1.75,3.6,.33),(.6,.6,.66),bd,.03);LP=lamp((1.75,3.6,.66),26);field(lambda x,y:0*x-.4,-30,30,6,60,8,8,smat('#b7a86a',.95,1.6,.5,.06,.2));T=tree(smat('#5f8a3c',.7,4,.2,.02,.3),smat('#6b4a30'),4);T.location=(1.6,11,-.4);SU=Lt('SUN',(-2.2,12,5.0),(.1,2.6,.5),0,(1,.72,.44),.03);A_=Lt('AREA',(.8,-1.6,2.5),(0,3,.6),14,(.80,.78,1),1.8);WL_=Lt('AREA',(0,4.4,1.8),(0,2,.4),14,(.62,.68,1),1.4);RY=shaft((-1.0,5.1,2.5),(.35,2.2,.3),.42,.75,.26)
        def frame(t): e=t/DUR;k=sm(1.0,6.4,t);mx.default_value=k;bg.inputs[1].default_value=.8+.5*k;c=np.array((.10,.09,.24))*(1-k)+np.array(PALS['dawn'][0][1])*k;hzall(tuple(c),.45+.5*k);[q.at(t,.55) for q in cu];LP(t,1-.45*k);CB.rotation_euler=(0,.075*S5(t*1.5)*math.exp(-t*.12),0);SU.data.energy=4.6*k;A_.data.energy=14+48*k;WL_.data.energy=14+38*k;WL_.data.color=(.62+.38*k,.68+.12*k,1-.42*k);RY.color=(1,1,1,k);RY.hide_render=k<.03;camera((.75-.6*e,-1.2+.75*e,1.62-.08*e),(-.02,2.9,.82),32,6,(-.15,2.7,.5))
elif SH==499:
    # cover picture
    PH=hzc('dusk',.9);sky('dusk',k=.85,az=30,glow_=1.0);SE=Sea((1.2,0),3.5,900,(330,330),amp=.62,deep='#1c4a70',shal='#5fa6ae',**PH);warm(2.4,(-5,-6,4),(1,.66,.40));Lt('AREA',(4,-6,4),(1.4,0,1),240,(.80,.80,1),4.);SU=ball((70,300,26),13,emat((1,.42,.13),4.),(1,1,1),None,4);SU.visible_shadow=False;HL=Star((70,302,26),80,(1,.45,.18),1.1);B=Boat(hole=True,mast=False);SE.boats=[B];K=onboat(sailor(),B);U=onboat(Act(SON),B);B.pl.hide_render=True;NK=khi((1.1,-1.35,.62),.55,70);PLK=ply('plk',[(-.32,-.11,0),(.32,-.11,0),(.32,.11,0),(-.32,.11,0)],B.ms[2],.035);PLK.location=(-.55,-1.95,.10);PLK.rotation_euler=(.12,.10,.35);MB=bpy.data.metaballs.new('wat');MB.resolution=MB.render_resolution=.012;MB.threshold=.35;MO=bpy.data.objects.new('wat',MB);bpy.context.scene.collection.objects.link(MO);WM=bpy.data.materials.new('watm');WM.use_nodes=True;WP=[n for n in WM.node_tree.nodes if n.type=='BSDF_PRINCIPLED'][0];WP.inputs['Base Color'].default_value=(.82,.95,1,1);WP.inputs['Transmission Weight'].default_value=.85;WP.inputs['IOR'].default_value=1.33;WP.inputs['Roughness'].default_value=.04;WP.inputs['Emission Color'].default_value=(.75,.93,1,1);WP.inputs['Emission Strength'].default_value=.16;MB.materials.append(WM)
    def frame(t):
        B.at(t,1.80,.3,1.45,SE,dz=.02,roll=-.30,k=.3);SE.at(t);HL.at(t);bpy.context.view_layer.update();c=B.g.matrix_world@Vector(B.pc)
        K.at(t,(-.05,.80,.24),-1.45+.30,pit=-.10,yaw=.30,roll=-.05,bl=1.,big=1.22,smile=-.55,op=.5,mw=.35,lean=.05,R=blend('chest','raise',.3,-1),L=np.array([.33,-.06,1.02,.33,-.13,1.24,-.6,-.1,.8,-.8,-.4,0]));U.at(t,(-.05,-.80,.24),-1.45-.30,pit=-.10,yaw=-.30,roll=.06,bl=1.,big=1.25,smile=-.55,op=.75,mw=.35,lean=.05,R=np.array([.33,-.06,1.02,.33,-.13,1.24,.6,-.1,.8,.8,-.4,0]),L=blend('chest','open',.4,1));NK.at(t,(c.x,c.y-.10,c.z),r=.50);r=random.Random(5)
        MB.elements.clear()
        def mb(p,q): e=MB.elements.new();e.co=p;e.radius=q
        for w0 in range(5):
            b=w0*1.257+.4;v=.10+.10*r.random();hh=r.uniform(.72,1.12)
            for q in range(46):
                u=q/45*(.80+.15*r.random());z=c.z+.06+hh*4*u*(1-u)
                if u>.55 and r.random()<.55: continue
                mb((c.x+math.cos(b)*v*(.15+2.1*u)+r.uniform(-.01,.01),c.y-.10+math.sin(b)*v*(.15+1.2*u),z),(.075-.045*u)*r.uniform(.75,1.15))
        for q in range(34): u=r.uniform(.3,.95);a=r.uniform(0,6.283);mb((c.x+math.cos(a)*.42*u,c.y-.10+math.sin(a)*.2,c.z+.1+r.uniform(.8,1.25)*4*u*(1-u)),r.uniform(.016,.034))
        camera((.42,-5.7,1.85),(.42,.2,1.36),36,10,(1.7,-.2,1.))
r=S.render;r.engine='CYCLES';cy=S.cycles;cy.device='CPU';cy.samples=int(os.environ.get('SPP',4));cy.use_adaptive_sampling=True;cy.adaptive_threshold=.05;cy.max_bounces=4;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.denoising_prefilter='FAST';cy.seed=3
r.resolution_x=int(os.environ.get('W',960));r.resolution_y=r.resolution_x*9//16;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.08;r.image_settings.file_format='PNG';r.use_persistent_data=True;r.threads_mode='FIXED';r.threads=int(os.environ.get('TH',2))
FPS=float(os.environ.get('FPS',12));D_='f%02d'%SH
finish(SH);cy.use_light_tree=False;cy.max_bounces=3;cy.diffuse_bounces=2;cy.glossy_bounces=1;cy.transmission_bounces=1;cy.transparent_max_bounces=(24 if 1 else 4)
if A[1]=='steps':
    import pickle;LOGGING[0]=True;C_=[];ids={}
    for q in range(int(DUR*50)):
        i0=len(LOG);frame(q/50);C_.append((q/50,tuple(co.location),tuple(co.matrix_world.to_3x3().col[0])))
    pickle.dump(([(t,ids.setdefault(k,len(ids)),*r_) for t,k,*r_ in LOG],C_),open(f'ep4/steps_{SH:02d}.pkl','wb'));json.dump(ELS,open(f'ep4/els_{SH}.json','w'));print('logged',len(LOG));sys.exit()
if A[1]=='still': lst=[(f'ep4/v/s_{SH:02d}_{i}.png',float(t)) for i,t in enumerate(A[2:])]
else: os.makedirs(D_,exist_ok=True);n=int(round(DUR*FPS))+1;CUT=json.load(open('cut.json')).get(str(SH),[0,DUR]) if False else [0,DUR];lst=[(f'{D_}/{i:04d}.png',i/FPS) for i in range(int(A[2]),n,int(A[3])) if CUT[0]-1.01/FPS<=i/FPS<=CUT[1]+1.01/FPS]
_c0=camera;_fr=[None]
FRAME=''
for fn,t in lst:
    if A[1]!='still' and os.path.exists(fn): continue
    t0=time.time();frame(t);[setattr(o,'rotation_euler',co.rotation_euler) for d_ in DUSTS for o in d_.o];_fr[0]=_fr[0] or (FRAME and frame_leaves(FRAME));r.filepath=os.path.abspath(fn)[:-4]+'_t.png';bpy.ops.render.render(write_still=True);os.replace(r.filepath,fn);print('F',fn,round(time.time()-t0,1),flush=True)
print('part done')
