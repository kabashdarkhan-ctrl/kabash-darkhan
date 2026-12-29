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
