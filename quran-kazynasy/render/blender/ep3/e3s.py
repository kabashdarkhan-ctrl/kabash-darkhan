# nur.py <shot> still <t> [t..]  |  nur.py <shot> part <k> <n>      env: FPS, W, SPP
import sys,os
A=sys.argv[1:];SH=int(A[0]);sys.argv=sys.argv[:1];exec(open('nur_lib.py').read())
import json
import json;DUR={s['n']:s['dur'] for s in json.load(open('ep3/nur_shots.json'))}.get(SH,5.);S5=math.sin;_z=np.load('ep3/stems.npz');_env.update({k:_z[k] for k in _z.files})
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
# ---------- shots
if SH==302:
    sandy(6,H=lambda x,y:.04*noise2(np.asarray(x,float),np.asarray(y,float),1.7,4),amb=0,hy=0,col='#b08d6e');nightset(1.15,1.5);hills(smat('#6d5a72',.95,.4,.6,.4,.25),6,60,130,110,17);well((2.05,-.2,0),0,True,False);NJ=Nur((2.05,-.2,1.2),1.0,(1,.86,.56),1.25,190);RY=shaft((2.05,-.2,.5),(2.05,-.2,6.5),.55,1.5,.42,(1,.84,.52));RY.color=(1,1,1,1);Lt('AREA',(-1,-7,3.5),(1.,0,.9),190,(.78,.76,1),4.);Lt('AREA',(2.,-6,3.),(2.05,0,.7),45,(1,.80,.62),3.);FB=line(10)
    PB=[(-3.35,1.35),(-1.95,1.75),(-.85,2.0),(.35,2.2),(1.10,1.5),(-.05,.75),(3.95,2.1),(-2.55,.35),(-1.30,.45),(4.55,1.2)]
    def frame(t):
        NJ.at(t)
        for i,(a,(x,y)) in enumerate(zip(FB,PB)): a.at(t,(x,y,0),math.atan2(2.05-x,1.6+y)*.8,pit=.10,yaw=.1*(-1)**i,smile=-.35,R=('clasp','chest','rest')[i%3],L='clasp' if i%3==0 else 'rest',big=1.05,bl=1.)
        camera((.4,-7.6,1.9),(.4,0,2.02),35,22,(1.75,0,1))
elif SH==301:
    sandy(6,sun=(-6,-8,6.5),e=3.6,elev=8,sc=(1,.80,.58));Lt('AREA',(3,-7,4),(0,0,1),200,(1,.86,.70),4.);MO=Mother()
    def frame(t): MO.at(t,(0,0,0),(0,.8,1.5708,2.6)[int(t)%4],smile=.7,R='clasp',L='clasp');camera((0,-4.2,1.3),(0,0,.84),46,11,(0,0,1))
elif SH==300:
    sandy(6,sun=(-6,-8,6.5),e=3.6,elev=8,sc=(1,.80,.58));Lt('AREA',(3,-7,4),(0,0,1),260,(1,.86,.70),4.);[palm((x,y,0),4.6,i,1.2) for i,(x,y) in enumerate(((-7.5,9),(7.8,9.5)))];FB=line();MO=Mother()
    PB=[(-3.1+1.24*i,1.2) for i in range(6)]+[(-2.48,-.25),(-1.24,-.25),(1.24,-.25),(2.48,-.25)]+[(.60,-.95)]
    def frame(t):
        for i,(a,(x,y)) in enumerate(zip(FB,PB)): a.at(t,(x,y,0 if i>5 else .0),-.10*x,smile=.6,R=('rest','chest','rest','clasp')[i%4],L=('rest','rest','open','clasp')[i%4] if i<10 else 'raise',big=1.05)
        MO.at(t,(-.06,-.40,0),.02,smile=.7,R='clasp',L='clasp');camera((0,-7.9,2.35),(0,.2,.80),41,11,(0,0,1))
elif SH==202:
    H=dunes(5,2.2,7.,(0,-6));nsand(H,hy=58);nightset(.95);moon=moonrise((-15,70,25));lithouse((4.2,17,float(H(4.2,17))),1.,90);pl=[palm((x,y,float(H(x,y))),4.,i+1,1.) for i,(x,y) in enumerate(((8.,18),(1.4,20),(9.5,21)))]
    def frame(t): e=sm(0,DUR,t)*.6+.4*t/DUR;camera((-2.4+2.0*e,-13+7*e,3.0-.7*e),(1.4,16,4.6-.5*e),32,16)
elif SH==203:
    room(win=(-1.35,1.35,1.0,2.55));night(.95);S.world.node_tree.nodes;HV=Heaven((0,60,14.5),1.05);bedset((-1.6,2.9,0),.0);boxm((1.75,3.9,.36),(.8,.6,.72),plain('#6b4527',.75,10,.5),.03);LP=lamp((1.75,3.9,.72),16);cu=[Curtain(-1.95,-1.05,4.50,.55,2.65,'#c98a5a'),Curtain(1.95,1.05,4.50,.55,2.65,'#c98a5a',1.)];carpet(.5,1.7,2.2,1.5);Lt('AREA',(0,4.3,2.2),(0,1,.4),26,(.45,.58,1),1.5);Lt('POINT',(0,-1,2.2),(0,0,0),14,(.5,.6,1),.8)
    def frame(t): e=t/DUR;LP(t);[c.at(t,.7) for c in cu];HV.at(t,sm(2.4,5.6,t),sm(-.6,1.2,t));k=sm(.5,3.4,t);camera((.1,-2.2+5.0*k,1.45+.05*k),(0,5+10*k,1.45+3.45*k),24+0*k,9,(0,5+20*k,2))
elif SH==204:
    room(win=(-.75,.75,1.05,2.3));nightset(1.0,.5);moonrise((7,62,14));cu=[Curtain(-1.15,-.05,4.50,.45,2.45,'#a8573f'),Curtain(1.15,.05,4.50,.45,2.45,'#a8573f',1.4)];carpet(0,2.2,3.0,2.0);boxm((.95,2.5,.20),(.75,.55,.40),plain('#6b4527',.75,10,.5),.03);LP=lamp((.95,2.5,.40),52)
    for x,y,c in((-.95,2.3,'#7c2f2c'),(-.35,3.1,'#27506a')): v,f=iso(lambda P:ell(P,(0,0,0),(.36,.34,.13)),(-.5,-.5,-.2),(.5,.5,.2),40);o=poly('cush',v,f,cloth(c,1.5));o.location=(x,y,.14)
    Lt('AREA',(0,3.85,2.),(0,.6,.3),16,(.45,.58,1),1.3);Lt('AREA',(-2,-2,2.4),(0,3,.8),9,(1,.7,.45),1.5);pt=lathe('pt',[(0,.16,1),(.1,.26,1),(.35,.32,1),(.55,.20,1),(.62,.14,1),(.68,.18,1)],plain('#a8552f',.7,14,.35),na=64,nz=50,yr=1,thick=.015);pt.location=(-2.1,4.1,0);NY=Nur((-.95,2.3,.78),.80,(1,.80,.46),1.,26);NJ=Nur((-.30,3.05,.60),.56,(1,.93,.78),1.05,16)
    def frame(t): e=t/DUR;NY.at(t);NJ.at(t);LP(t,1-.35*sm(3.2,3.7,t)*(1-sm(3.9,4.8,t)));[c.at(t,.8+.7*sm(2.8,3.8,t)) for c in cu];camera((-.7+.9*e,-1.9+.8*e,1.35),(.15,3.6,1.05),30,5,(.95,2.5,.6))
elif SH in(205,223):
    H=dunes(8,1.4,7.);rk=smat('#a07a5a',.95);campfire()
    if SH==205: nsand(H,hy=50);nightset(.80,.62);moonrise((13,60,18));EM=[ball((math.cos(a)*q,math.sin(a)*q,.10),.035,glow((1,.30,.06),6.),(1.2,1,.7),None,2) for a,q in((.3,.16),(1.5,.24),(2.7,.12),(3.9,.26),(5.1,.18),(5.9,.3))];FL=Lt('POINT',(0,0,.55),(0,0,0),34,(1,.42,.14),.2)
    else: sandy(8,H=H,sun=(-8,-2,3.6),e=4.,elev=5,sc=(1,.62,.36),amb=.34);EM=[]
    ps=[(a,2.0) for a in np.linspace(.35,5.93,10)];ms=[cloth(c,1.5) for c in('#7c5a3c','#5a5f6a','#8a4a38','#6a6a4a')]
    for i,(a,r_) in enumerate(ps): x,y=math.cos(a)*r_*1.25,math.sin(a)*r_;o=boxm((0,0,.035),(.80,.58,.06),ms[i%4],.025);o.location=(x,y,.04+float(H(x,y)));o.rotation_euler=(0,0,a+1.57)
    SF=[]
    for i,a in enumerate((.55,1.5,2.4,3.0)):
        x,y=math.cos(a)*3.3,math.sin(a)*2.6
        for q in(-1,1): cyl((x+q*.45,y+.35,-.1),(x,y+.35,1.45),.03,plain('#6b4527',.75,10,.5))
        for j in range(3): staff(x-.22+.2*j,y-.25,0,.0,-.38,1.62)
    if SH==205:
        FB=[Act(BRO[i],sit=True) for i in range(10)];Lt('AREA',(-3,-6,4),(0,0,.6),110,(.62,.72,1),4.);Lt('POINT',(0,0,1.0),(0,0,0),45,(1,.50,.20),.3)
        def talk(t):
            for i,(o,(a,r_)) in enumerate(zip(FB,ps)):
                x,y=math.cos(a)*r_*1.25,math.sin(a)*r_;rz=math.atan2(-x,y);k=ges(t,.6+.45*((i*3)%10),2.2+.45*((i*3)%10));o.at(t,(x,y,.07+float(H(x,y))),rz,yaw=.45*S5(t*.7+i*1.9),pit=.06,smile=-.15,op=.55*k*abs(S5(t*7+i)),R=blend('knee','open',k if i%2 else 0,-1),L=blend('knee','open',0 if i%2 else k,1),big=1.02)
    D=Dust(9,'#8d8a92' if SH==205 else '#cdbfae');rocks(20,(-9,9,-3,12),rk,(.06,.30),H,avoid=lambda x,y,s:math.hypot(x,y)<4.2)
    def frame(t):
        e=t/DUR;smoke(D,t,(0,0,.15),9,.30 if SH==205 else .20,2.2,.28)
        if SH==205: talk(t);q=.75+.25*S5(t*2.1)*S5(t*3.7);FL.data.energy=34*q;[setattr(o,'scale',(1.2*q,q,.7*q)) for o in EM]
        camera((-2.6+1.5*e,-5.6+.5*e,2.1-.3*e),(0,.7,.55),32,6,(0,0,.2))
elif SH in(206,224):
    if SH==206:
        H=lambda x,y:.04*noise2(np.asarray(x,float),np.asarray(y,float),1.4,5);sd=smat('#c49a6c',.95,1.6,.5,.06,.2);hw=smat('#c49a6c',.95,1.6,.5,.06,.2);polar(1.03,sd,H,c=(0,0));hills(smat('#a47c5e',.95,.4,.6,.4,.25),6,42,115,110,24);world(6,230,.34);Lt('SUN',(-7,-3,4.4),(0,0,0),3.9,(1,.66,.40),.05);well((0,0,0),7.,True,True);W=Lt('POINT',(0,0,-5.6),(0,0,0),70,(.55,.78,1),.5)
        fp=plain('#a67f57',.98,4,.3);v,f=iso(lambda P:smin(ell(P,(0,-.045,0),(.052,.075,.02)),ell(P,(0,.075,0),(.043,.05,.02)),.03),(-.1,-.16,-.04),(.1,.16,.04),30);v[:,2]*=.22;b0=poly('fp',v,f,fp);b0.location=(0,0,-90)
        for k in range(4):
            for i in range(16): u=i/15;x=(-2.6+k*.75)*(1-u)**1.2+(-.55+.38*k)*u+(.11 if i%2 else -.11);y=-8.2+6.6*u-.17*((k*5)%4);x+=.05*S5(i*3+k*2);o=inst(b0,(x,y,float(H(x,y))+.004),-.18*(1-u)+(.12 if i%2 else -.12)+.2*S5(i*7+k),1.15)
        bk=bucket();bk.location=(1.6,-.75,0);rp=rope([(1.6,-.75,.55),(1.35,-1.05,.05),(1.05,-1.25,.03),(1.3,-1.55,.03),(1.7,-1.35,.03)]);rocks(20,(-9,9,-4,12),smat('#a98660',.95),(.06,.35),avoid=lambda x,y,s:abs(x)<2.8 and y<2)
        def frame(t): e=t/DUR;k=sm(1.3,3.9,t);camera((-1.6+1.6*k,-6.4+5.55*k,1.35+1.75*k),(0,-1.2*(1-k)+.12*k,.45-1.6*k),30-3*k,8,(0,-.6*(1-k),.4-2.*k))
    else:
        # looking up from the bottom of the well to the open sky
        world(24,230,.75)
        for k in range(26): ring(-6.2+.24*k,.80,13,.24,seed=3+k%3)
        wd=plain('#6b4527',.75,10,.5);cyl((-1.2,0,2.1),(1.2,0,2.1),.052,wd);cyl((-.07,0,2.1),(.07,0,2.1),.17,wd);R1=RopeLine();Lt('SUN',(-3,-2,7),(0,0,0),3.4,(1,.84,.62),.05);Lt('POINT',(0,0,-3.),(0,0,0),20,(.65,.8,1),.4);B0=Bird(1.);B=[B0]+[Bird(.9,B0) for _ in range(3)];pf=Dust(5,'#f6efe6')
        def frame(t):
            e=t/DUR;R1.put([(0,.18,2.0),(0,.18,.2),(.04*S5(t*1.1),.20,-3.6)]);k=sm(.2,4.6,t)
            for i,b in enumerate(B): a=t*.75+i*.55;b.at(t,(2.0*math.cos(a)*1.2,2.0*math.sin(a),9+.3*i),a+3.1416,roll=.2)
            for i in range(5): pf.put(i,(-7+3.2*i+.45*t,3-1.7*i+(i%2)*4,26),4.2,.55)
            camera((.10,-.10,-5.2+2.4*k),(.0+.03*S5(t*.6),.02,8),24,9,(0,0,0))
elif SH==207:
    H=lambda x,y:.008*noise2(np.asarray(x,float),np.asarray(y,float),1.7,4);g_=smat('#8a7a68',.55,1.6,.5,.06,.2);field(H,-60,60,-18,70,240,200,g_);hills(smat('#5a5a66',.95,.4,.6,.4,.25),7,48,110,110,18);night(.55,False);Lt('SUN',(-5,-6,9),(0,0,0),.85,(.55,.68,1),.10);lithouse((0,5.2,0),1.15,150);house(-6.2,8.6,3.0,2.3,.35,0);house(6.6,9.4,3.1,2.4,-.4,2);T=tree(smat('#4f6a3a',.7,4,.2,.02,.3),smat('#6b4a30'),4,2600);T.location=(-3.4,4.6,0);LP=lamp((1.13,5.0,1.55),1)
    m,t_,b=nt('rain');em=N(t_,'ShaderNodeEmission');em.inputs[0].default_value=(.62,.74,1,1);em.inputs[1].default_value=.42;tr=N(t_,'ShaderNodeBsdfTransparent');mx=N(t_,'ShaderNodeMixShader');mx.inputs[0].default_value=.42;t_.links.new(tr.outputs[0],mx.inputs[1]);t_.links.new(em.outputs[0],mx.inputs[2]);t_.links.new(mx.outputs[0],next(x for x in t_.nodes if x.type=='OUTPUT_MATERIAL').inputs[0]);rn=np.random.default_rng(4);n=900;RP=np.stack([rn.uniform(-7,7,n),rn.uniform(-4.2,7,n),rn.uniform(0,7,n)],1);RO=poly('rain',np.zeros((n*4,3)),np.arange(n*4).reshape(n,4),m);RO.visible_shadow=False;RO.visible_diffuse=False
    SPL=[cyl((0,0,0),(0,0,.004),.5,plain('#4d5a6c',.08,3,.1),n=40) for _ in range(5)]
    for o,(x,y,s_) in zip(SPL,((-1.4,.5,1.),(1.9,-.4,1.3),(-3.2,-1.3,1.1),(.6,1.6,.7),(3.6,1.7,.9))): o.location=(x,y,float(H(x,y))+.012);o.scale=(s_*1.5,s_*.7,1);o.modifiers.clear()
    def frame(t):
        e=t/DUR;LP(t);k=sm(DUR*.55,DUR,t);z=(RP[:,2]-7.5*t)%7;P=np.stack([RP[:,0]+.08*z,RP[:,1],z],1);w=.0032;V=np.stack([P+[-w,0,0],P+[w,0,0],P+[w+.026,0,.30],P+[-w+.026,0,.30]],1).reshape(-1,3);RO.data.vertices.foreach_set('co',V.astype('f4').ravel());RO.data.update();camera((-1.8+1.6*e,-6.9+2.4*e,1.55),(.15+.45*e,5,1.75),32,7,(1,3.4,1.6))
elif SH in(208,209):
    H=dunes(4,1.9,7.5);H2=lambda x,y:H(x,y);sd=smat('#c49a6c',.95,1.6,.5,.06,.2);polar(1.03,sd,H2);hills(smat('#a47c5e',.95,.4,.6,.4,.25),6,60,130,110,24);world(8,230,.36);Lt('SUN',(-7,-5,6),(0,0,0),3.7,(1,.74,.46),.05);well((0,0,0),7.,True,True);K=Act(CARV);bk=bucket();R1=RopeLine()
    if SH==208:
        Q=Quad('camel');C=[Q]+[Quad('camel',src=Q) for _ in range(3)];M=[Act(CARV2),Act(CARV3)];v=1.05;P0=[(-9.8+3.6*i*-1,4.6+.35*i) for i in range(4)];PC=[Path(lambda t,p=p:(p[0]+v*t,p[1]-.05*t),DUR+1,stride=1.45) for p in P0];PM=[Path(lambda t,p=p:(p[0]+v*t,p[1]-.05*t),DUR+1,stride=1.05) for p in((-7.9,4.15),(-11.6,4.3))];RL=[RopeLine(16,.013,6) for _ in range(3)];KP=Path(lambda t:(-3.4+1.02*sdist(t,.8,1.9,1.4)[0],-1.9+.35*sdist(t,.8,1.9,1.4)[0]),DUR+1,stride=1.0);T0=3.35
        def frame(t):
            e=t/DUR
            for q,P in zip(C,PC): (x,y),h,w=P(t);q.at(t,(x,y,float(H(x,y))),h,walk=w,yaw=-.12*sm(1,3,t))
            for a,P in zip(M,PM): (x,y),h,w=P(t);a.at(t,(x,y,float(H(x,y))),h,walk=w,yaw=.2*S5(t*.8))
            for i,r_ in enumerate(RL): a=C[i].b.matrix_world;bpy.context.view_layer.update();p0=C[i].tl.matrix_world@Vector((0,-.1,.05));p1=C[i+1].h.matrix_world@Vector((0,-.40,-.05));r_.put(sag(p0,p1,.28))
            (x,y),h,w=KP(t);k=sm(3.2,3.9,t);g=ges(t,3.5,5.7,.5,.5);K.at(t,(x,y,float(H(x,y))),h+(-.10-h)*k,walk=w if w[2]>.02 else None,op=voice(SH,t,'K'),happy=.6*sm(3.4,3.9,t),smile=.8,R=blend('rest','raise',g,-1),L=blend('rest','point',ges(t,3.7,5.6),1),yaw=-.35*k,pit=.02,big=1+.12*k)
            bk.location=(1.55,-.70,0);R1.put([(1.55,-.70,.55),(1.35,-1.0,.04),(1.05,-1.25,.03),(1.3,-1.5,.03)]);k2=sm(2.6,4.0,t);camera((1.2-2.0*k2,-8.8+3.4*k2,2.0-.55*k2),(-1.6+1.2*k2,2.0-1.6*k2,1.55-.35*k2),30+3*k2,8,(-1.0,-.8+2*(1-k2),1.1))
    else:
        Q=Quad('camel');C=[Q]+[Quad('camel',src=Q) for _ in range(2)];GL=Lt('SPOT',(0,0,-2.5),(0,0,4),0,(1,.86,.55),.5);GL.data.spot_size=1.5;RY=shaft((0,0,-.4),(0,0,2.3),.62,.86,.34,(1,.82,.50));M=Act(CARV2)
        def frame(t):
            e=t/DUR;l=sm(1.4,3.0,t);pu=t*2.6;pl=.5+.5*S5(pu);K.at(t,(-.42,1.46,0),.16,pit=.30-.10*l,yaw=.02,op=.55*ges(t,1.9,4.2,.4,.4),smile=.5,happy=0,big=1+.32*sm(1.6,2.3,t),lean=.16-.06*pl,R=np.array([.27,-.13,.86-.05*pl,.10,-.33,.88-.14*pl,.35,-.6,.2,.9,0,.2]),L=np.array([.27,-.13,.80+.05*pl,.07,-.36,.76+.14*pl,-.35,-.6,.2,-.9,0,.2]));bpy.context.view_layer.update()
            a=K.D['mitt'][0].matrix_world.translation;b=K.D['mitt'][1].matrix_world.translation;hi,lo=(a,b) if a.z>b.z else (b,a);R1.put([(.02,.02,-3.2),(.02,.02,2.28),(.0,.12,2.31),(-.03,.28,2.2),tuple(hi+Vector((0,-.02,0))),tuple(lo+Vector((0,-.02,0))),(.12,1.35,.35),(.35,1.6,.05)])
            M.at(t,(.62,1.62,0),-.35,pit=.18,yaw=-.15,big=1+.28*sm(1.9,2.5,t),R='chest',L=blend('rest','open',sm(2.0,2.6,t),1),op=.35*sm(2.1,2.5,t),smile=.4)
            for q,(x,y,r_) in zip(C,((-3.9,6.2,1.1),(3.9,6.6,-.9),(.7,8.8,.5))): q.at(t,(x,y,float(H(x,y))),r_,yaw=.2*S5(t*.5+x))
            GL.data.energy=700*l;RY.color=(1,1,1,.30+.70*l if l>0 else 0);RY.hide_render=l<.02;bk.location=(0,0,-90);camera((1.0-.8*e,-4.5+.45*e,1.72),(.12,1.2,1.12),36,5,(0,1.2,1.2))
elif SH==210:
    sandy(6,sun=(-7,-3,4.4),e=3.9,elev=6,sc=(1,.68,.42));well((2.5,1.7,0),0,True,False);st=stmats();v,f=iso(lambda P:smax(ell(P,(0,0,0),(.75,.55,.42)),P[...,2]-.24,.05)+.03*noise3(P,.4,3,3),(-1,-.8,-.5),(1,.8,.4),70);poly('slab',v,f,st[1]).location=(0,0,.12);coins((0,-.05,.355));v,f=iso(lambda P:smin(ell(P,(0,0,.08),(.15,.13,.11)),cap(P,(.0,0,.16),(.05,0,.27),.045,.06),.05)+.015*noise3(P,.1,3,2),(-.25,-.25,-.1),(.25,.25,.4),50);pu=poly('purse',v,f,cloth('#8a4a38',1.4));pu.location=(-.40,.16,.37);Q=Quad('camel');C=[Q]+[Quad('camel',src=Q) for _ in range(3)];M=[Act(CARV),Act(CARV3)];PC=[rpath((-1.6+3.5*i,7.6+.3*i),(-.9,.22),1.45) for i in range(4)];PM=[rpath((-3.4,7.4),(-.9,.22),1.05),rpath((3.3,7.2),(-.9,.22),1.05)]
    def frame(t): e=t/DUR;[qgo(q,P,t) for q,P in zip(C,PC)];[go(a,P,t) for a,P in zip(M,PM)];camera((.35-.5*e,-3.0+.1*e,1.25),(-.12,1,.80+.05*e),38,3.2+3*e,(0,0,.4) if t<1.5 else (0,7*sm(1.5,2.6,t),.6))
elif SH==240:
    sandy(6,H=lambda x,y:.05*noise2(np.asarray(x,float),np.asarray(y,float),1.7,4)-1.4*np.exp(-((np.asarray(y,float)-15)/5.2)**4),sun=(-7,-3,4.4),e=3.9,elev=6,sc=(1,.68,.42),hy=0);river(8.5,21.5,-.28);palace((3.,33,0),1.25);[house(x,y,3.1,2.4,r_,i) for i,(x,y,r_) in enumerate(((-12,28,.2),(-8.4,30,-.1),(-15.5,31,.2),(16,29,-.2),(20,31,-.2),(-19,28,.1)))];ls=smat('#d8b184',.95,.5,.3,.05,.1);pyramid(-30,95,34,ls);pyramid(-3,125,28,ls);[palm((x,y,0),4.4,i,s_) for i,(x,y,s_) in enumerate(((-9,24,1.2),(-5.4,25,1.),(11,24.5,1.2),(14,25,1.),(-4.6,1.8,1.05),(5.6,3,1.1),(-17,24,1.1)))];grass(260,(-14,14,6.4,8.4),smat('#7f9a4a',.8,9,.1,.01),h=.3);Q=Quad('camel');C=[Q]+[Quad('camel',src=Q) for _ in range(2)];PC=[rpath((-2.3+3.4*i,3.4),(-.9,.05),1.45) for i in range(3)];M=Act(CARV);PM=rpath((-4.2,3.3),(-.9,.05),1.05)
    def frame(t): e=t/DUR;[qgo(q,P,t) for q,P in zip(C,PC)];go(M,PM,t);camera((-1.6+.8*e,-9.+1.2*e,6.6+.3*e),(.8,20,1.0),32,12)
elif SH in(211,231,212):
    if SH==211:
        y1=hall(5,back=True);world(12,230,.5);Lt('SUN',(-5,16,7.5),(0,5,0),3.4,(1,.76,.46),.03);Lt('AREA',(0,-2,3.6),(0,5,1),170,(1,.80,.58),3.5);Lt('AREA',(0,13.0,2.4),(0,4,.6),300,(1,.82,.58),2.4);boxm((0,40,-.2),(60,50,.1),smat('#d8b184',.95,.5,.3,.05,.1),.01);[palm((x,y,0),4.4,i,1.) for i,(x,y) in enumerate(((-1.9,20),(1.6,24)))];RY=[shaft((q*1.0-2.6,9.5-3*q,4.4),(q*1.0+.3,7.5-3*q,0),.20,.55,.16) for q in(0,1,2)]
        def frame(t): e=t/DUR;camera((-.55+.7*e,-3.6+2.7*e,1.55),(.1,9,1.95),27,9,(0,5,1.6))
    elif SH==231:
        ms=[smat(c,.95,2.2,.7,.04,.22) for c in('#8d7a64','#9b876e','#7f6e5a')];blocks(-4,4,0,3.6,3.4,(-.72,.72,0,2.42),.45,.5,3,ms);boxm((0,0,-.05),(8,9,.1),smat('#9a7d5e',.9,2.,.4,.03,.2),.01);D_R=pdoor((-.72,3.32,0),1.44,2.40);boxm((0,2,3.66),(9,10,.1),ms[1],.01);boxm((0,60,-.12),(200,104,.1),smat('#d8b184',.95,.5,.3,.05,.1),.01);blocks(-3.,3.,0,3.6,6.6,(.0,.55,1.75,2.4),.45,.4,5,ms);[boxm((q*3.0,5,1.8),(.3,3.6,3.6),ms[1],.02) for q in(-1,1)];world(14,230,.35);Lt('SUN',(3.2,14,6.8),(.2,4.5,.3),5.,(1,.82,.54),.02);tor=glow((1,.45,.12),6.);FL=[]
        for q in(-1,1): cyl((q*1.55,3.05,1.55),(q*1.5,2.95,1.95),.045,wood,.06);f_=lathe('fl',[(0,.03,1),(.08,.075,1),(.18,.05,1),(.32,.004,1)],tor,na=24,nz=20,yr=1);f_.location=(q*1.5,2.95,1.94);FL.append((f_,Lt('POINT',(q*1.45,2.62,2.2),(0,0,0),55,(1,.55,.24),.12)))
        WL_=Lt('AREA',(0,5.0,2.),(0,3,.6),45,(1,.80,.52),.8)
        def frame(t):
            e=t/DUR;k=sm(.35,1.65,t);sh=.012*math.exp(-max(0,t-1.65)*6)*S5(t*60) if t>1.65 else 0;D_R.rotation_euler=(0,0,1.35*(1-k)+0);WL_.data.energy=45*(1-.6*k)
            for i,(f_,l) in enumerate(FL): q=1+.10*S5(t*11+i)+.06*S5(t*19);f_.scale=(1,1,q);l.data.energy=55*q
            camera((.75-.3*e,-1.9+.3*e+sh,1.5),(0,3.4,1.25),33,6,(0,3.3,1.2))
    else:
        ms=[smat(c,.95,2.2,.7,.04,.22) for c in('#8d7a64','#9b876e','#7f6e5a')];blocks(-3.6,3.6,0,3.6,4.,(-.55,.55,1.55,2.55),.45,.5,3,ms);[boxm((q*3.0,1,1.8),(.4,7,3.6),ms[1],.02) for q in(-1,1)];boxm((0,.9,3.66),(7.4,6.6,.1),ms[1],.01);boxm((0,1,-.05),(6,7,.1),smat('#7a6650',.9,2.,.4,.03,.2),.01);[cyl((x,3.9,1.5),(x,3.9,2.6),.03,plain('#4a4648',.45,20,.3)) for x in(-.28,0,.28)]
        for i in range(7): o=boxm((-1.7+.05*i,2.9-.0*i,.04+.0*i),(1.5,.9,.10),cloth('#8a7348',2.),.04) if i<1 else None
        lathe('jug',[(0,.13,1),(.08,.2,1),(.3,.22,1),(.46,.10,1),(.54,.13,1)],plain('#a8552f',.7,14,.35),na=48,nz=40,yr=1,thick=.012).location=(1.5,3.1,0);bg=night(.9);nt_=S.world.node_tree;lk=bg.inputs[0].links[0].from_socket;mxw=N(nt_,'ShaderNodeMix',data_type='RGBA');nt_.links.new(lk,mxw.inputs[6]);mxw.inputs[7].default_value=(.42,.66,1.,1);nt_.links.new(mxw.outputs[2],bg.inputs[0]);moon=moonrise((0,60,24),2.);halo=bpy.data.objects['halo'];SU=Lt('SUN',(0,8,6),(0,2,0),0,(1,.80,.52),.02);ML=Lt('AREA',(0,3.8,2.2),(0,1,.2),20,(.5,.65,1),.9);Lt('AREA',(0,-2,2.6),(0,3,1),9,(.75,.7,.8),2.);RY=shaft((0,4.1,2.05),(0,1.6,.0),.52,.75,.42)
        def frame(t):
            c=(t/DUR)*3.0;d=c%1;dn=.5+.5*math.cos(6.2832*d);day_=1-sm(.25,.62,dn);nn=1-day_;u=((d+.5)%1);x=-9+18*u;moon.location=(x,60,20+6*S5(u*3.1416));halo.location=(x,62.4,20+6*S5(u*3.1416));moon.hide_render=halo.hide_render=nn<.05;mxw.inputs[0].default_value=day_;bg.inputs[1].default_value=.9;q=(d-.5)*2;SU.data.energy=5.5*day_;aim(SU,(-5*q,9,7.),(0,2,0));ML.data.energy=20*nn+34*day_;ML.data.color=(.5+.5*day_,.65+.2*day_,1-.35*day_);RY.color=(1,1,1,.55*day_+.15*nn);e=t/DUR;RY.location.x=0;camera((.55-.5*e,-1.35+.6*e,1.5),(0,4,1.75),30,8,(0,3.8,1.9))
elif SH in(213,233):
    if SH==213:
        hall(4,back=False);wl=smat('#e0bd8e',.92,1.4,.3,.02,.14);wallhole(6.4,-4.4,4.4,4.8,(1.0,2.5,1.2,3.0),wl);nightset(.8,.4);moonrise((12,62,22),2.6);gd=plain('#d9a441',.4,20,.2);bd=plain('#7a4f2c',.7,10,.5);[boxm(l,s_,m,.05) for l,s_,m in(((-.55,3.4,.30),(1.9,3.0,.22),bd),((-.55,3.4,.50),(1.75,2.8,.20),cloth('#f3e6cc',1.5)),((-.55,4.95,.80),(2.0,.16,1.3),bd),((-.55,4.86,.98),(1.6,.05,.75),plain('#2f7f86',.7)),((-.55,4.83,.98),(1.3,.04,.50),gd))];[ball((-.55+q*.98,x,.16),.14,gd) for q in(-1,1) for x in(2.0,4.8)];K=Act(PHR,sit=True);bl=boxm((-.55,2.75,.68),(1.86,1.7,.16),cloth('#a5452f',1.4),.07);LP=lamp((1.0,2.9,.62),36);boxm((1.0,2.9,.31),(.55,.55,.62),bd,.03);Lt('AREA',(1.8,5.8,2.6),(-.4,3,.8),40,(.45,.58,1),1.2);Lt('AREA',(-2.4,-1.5,2.8),(-.5,3,1),34,(1,.72,.48),1.8)
        def frame(t): e=t/DUR;k=spring((t-.55)/.75) if t>.55 else 0;br=.02*S5(t*5);LP(t);K.at(t,(-.55,3.45,.60),.10,pit=.30*(1-k)-.03+br,bl=0. if t<.62 else (.0 if 2.25<t<2.36 else 1.),big=1+.30*k,op=.38*ges(t,.75,1.7,.2,.5),smile=-.2,R=blend('lap','chest',sm(.8,1.4,t),-1),L='lap',lean=.10*(1-k)-.02+br,yaw=.35*sm(1.6,2.3,t));camera((.35-.25*e,-1.1+.35*e,1.65),(-.42,3.4,1.25),36,5,(-.55,3.4,1.4))
    else:
        g_=smat('#7f9360',.95,3,.4,.03,.25);sandy(6,col='#a9a070',sun=(-6,-5,6),e=3.3,elev=10,amb=.42,hc='#8a8aa8',sc=(1,.82,.66));grass(420,(-9,9,-3,11),smat('#8aa35a',.8,9,.1,.01),h=.3);F_=cow7(1.12,'#b8683a');L_=cow7(.46,'#8d7a68');[fadeable(q.g) for q in F_];FP=[(-3.4,5.3,.55),(-.9,5.7,.25),(1.5,5.3,-.2),(4.0,5.6,-.55),(-2.4,8.3,.3),(.4,8.6,-.1),(3.2,8.3,-.35)];LP_=[rpath(((-4.3,-7.0,-2.7,-5.4,-8.1,-4.0,-6.8)[i],(-.3,-.2,1.2,1.3,1.1,2.7,2.6)[i]),(.88,.10),1.05) for i in range(7)];D=Dust(46,'#ece6ee');rn=random.Random(3);Q=[(rn.uniform(-8,8),rn.uniform(-1,12),rn.uniform(0,1),rn.uniform(1.2,2.6)) for _ in range(32)]
        def frame(t):
            e=t/DUR
            for i,(q,(x,y,r_)) in enumerate(zip(F_,FP)): k=1-sm(1.9+.22*i,2.9+.22*i,t);q.at(t,(x,y,0),r_,neck=.55*max(0,S5(t*.6+i)),yaw=.25*S5(t*.6+i*2));fade(q.g,k);D.put(32+i,(x,y-.6,.9+.6*(1-k)),1.5+1.0*(1-k),.9*math.sin(min(1,max(0,(t-1.8-.22*i)/1.9))*3.1416))
            for q,P in zip(L_,LP_): qgo(q,P,t,yaw=.15)
            for i,(x,y,p,r_) in enumerate(Q): q=(t*.12+p)%1;D.put(i,(x+1.5*q,y,.25+.35*q),r_*(.9+.5*q),.34*math.sin(q*3.1416))
            camera((-.6+.7*e,-7.2+.4*e,3.0),(-.15,3,.95),30,9,(0,2.6,1))
elif SH in(214,234):
    if SH==214:
        sandy(6,col='#a9a070',sun=(-6,-5,6),e=3.3,elev=10,amb=.42,hc='#8a8aa8',sc=(1,.82,.66));GE=ear('#7fa83a','#6f9440',.92,1,.10);DE=ear('#c09455','#a9834a',.86,2,.30);gs=[inst(GE,(-1.62+.30*i,.13*((i*3)%4),0),i*.9,1.62+.09*(i%3)) for i in range(7)];ds=[inst(DE,(1.75+.30*(i-3),.13*((i*5)%4),0),.5*S5(i*2.1),1.60+.08*(i%3)) for i in range(7)];gs=[o for o in gs];BG=Wheat(420,(-8,8,3.0,12),[GE],3,(.7,.95));D=Dust(20,'#ece6ee');rn=random.Random(3);Q=[(rn.uniform(-5,5),rn.uniform(1,7),rn.uniform(0,1),rn.uniform(.8,1.8)) for _ in range(20)]
        def frame(t):
            e=t/DUR;BG.at(t);[setattr(o,'rotation_euler',(.03*S5(t*1.3+i),.05*S5(t*1.6+i*.7),i*.9)) for i,o in enumerate(gs)];[setattr(o,'rotation_euler',(.02*S5(t*1.1+i),.04*S5(t*1.4+i*.9)+.05,.5*S5(i*2.1))) for i,o in enumerate(ds)]
            for i,(x,y,p,r_) in enumerate(Q): q=(t*.12+p)%1;D.put(i,(x+1.2*q,y,.12+.3*q),r_*(.8+.5*q),.16*math.sin(q*3.1416))
            k=sm(1.0,3.2,t);camera((-1.0+2.5*k,-2.35,1.32),(-.68+2.35*k,.4,1.22),40,4,(-.7+2.4*k,.15,1.2))
    else:
        hall(4);world(12,230,.5);Lt('SUN',(-5,16,7.5),(0,5,0),3.6,(1,.76,.46),.03);Lt('AREA',(0,-2.6,3.4),(0,3,1),190,(1,.82,.62),3.);C=[Act(o) for o in ADV];pos=((-1.55,2.5,.42),(-.5,3.0,.12),(.62,2.9,-.18),(1.62,2.4,-.45))
        def frame(t):
            e=t/DUR
            for i,(x,y,r_) in enumerate(pos): k=ges(t,.25+.18*i,1.7+.15*i,.45,.6);C[i].at(t,(x,y,.05*k*0),r_,R=blend('rest','open',k,-1),L=blend('rest','open',k,1),roll=(.14,-.12,.13,-.14)[i]*k,yaw=(.4,-.3,.35,-.4)[i]*S5(t*2.4+i)*.6,sq=-.03*k,smile=-.35,big=1.05)
            camera((-.2+.35*e,-1.9+.2*e,1.45),(.03,2.7,1.12),35,6,(0,2.6,1.2))
elif SH in(215,235,236):
    dry=SH==235;E1=[ear('#dca63c','#c99a48',1.15,k,.16+.06*k) for k in range(4)]
    if SH==215:
        sandy(6,sun=(-8,-3,4.6),e=4.0,elev=7,sc=(1,.70,.40),amb=.36,mx=20,hc='#9a8a5e');W=Wheat(3000,(-9,9,-2.2,17),E1,2,(.75,1.1),1.35);Lt('AREA',(4,-6,4),(0,1,.5),140,(1,.84,.62),4);[palm((x,y,0),4.4,i,1.1) for i,(x,y) in enumerate(((-8,17),(7,18),(10,16)))]
        def frame(t): e=t/DUR;W.at(t);camera((-1.4+1.6*e,-4.3+.9*e,1.45+.35*e),(.4,6,1.05),30,7,(0,.6,.9))
    elif SH==235:
        # cracked dry earth
        cr=smat('#b98e63',.97,2.,.6,.04,.22);t_=cr.node_tree;b=next(n for n in t_.nodes if n.type=='BSDF_PRINCIPLED');tc=N(t_,'ShaderNodeTexCoord');vo=N(t_,'ShaderNodeTexVoronoi',feature='DISTANCE_TO_EDGE');vo.inputs['Scale'].default_value=1.55;nz=N(t_,'ShaderNodeTexNoise');nz.inputs['Scale'].default_value=2.5;ad=N(t_,'ShaderNodeVectorMath',operation='MULTIPLY_ADD');t_.links.new(tc.outputs['Object'],nz.inputs['Vector']);t_.links.new(nz.outputs[1],ad.inputs[0]);ad.inputs[1].default_value=(.35,.35,0);t_.links.new(tc.outputs['Object'],ad.inputs[2]);t_.links.new(ad.outputs[0],vo.inputs['Vector']);mr=N(t_,'ShaderNodeMapRange');mr.inputs['From Max'].default_value=.055;t_.links.new(vo.outputs[0],mr.inputs['Value']);l=b.inputs['Base Color'].links[0].from_socket;mx=N(t_,'ShaderNodeMix',data_type='RGBA');t_.links.new(mr.outputs[0],mx.inputs[0]);mx.inputs[6].default_value=lin('#4a3222')+[1];t_.links.new(l,mx.inputs[7]);t_.links.new(mx.outputs[2],b.inputs['Base Color']);bp=N(t_,'ShaderNodeBump');bp.inputs['Strength'].default_value=1.;bp.inputs['Distance'].default_value=.10;t_.links.new(mr.outputs[0],bp.inputs['Height']);nk=b.inputs['Normal'].links[0].from_socket if b.inputs['Normal'].links else None
        if nk: t_.links.new(nk,bp.inputs['Normal'])
        t_.links.new(bp.outputs[0],b.inputs['Normal']);field(lambda x,y:.03*noise2(x,y,1.7,4)*np.clip((60-y)/20,0,1),-220,220,-18,240,300,200,cr);poly('far',np.array([(-9000,-9000,-.10),(9000,-9000,-.10),(9000,9000,-.10),(-9000,9000,-.10)],float),[(0,1,2,3)],cr);_o=set(bpy.data.objects);hills(smat('#a47c5e',.95,.4,.6,.4,.25),8,42,115,110,22);[setattr(o,'location',(0,0,-1.6)) for o in set(bpy.data.objects)-_o];world(14,230,.42);Lt('SUN',(-5,-3,8),(0,0,0),4.6,(1,.82,.56),.03);DE=ear('#b99a68','#a8895a',.62,5,.50);[inst(DE,(x,y,0),r_,1.) for x,y,r_ in((-1.3,.6,.4),(.2,1.4,2.),(1.7,.3,1.2),(2.6,2.6,.1),(-2.7,2.9,3.),(.9,4.2,1.))];tr=plain('#6f5138',.92,12,.6);tube('dt',[(-3.6,7.2,-.1),(-3.5,7.2,1.3),(-3.7,7.2,2.6),(-3.4,7.2,3.4)],[.20,.15,.10,.03],tr,None,.12,1,na=20,n=40);[tube('db',p,[.08,.05,.015],tr,None,.1,2,na=12,n=24) for p in([(-3.55,7.2,1.7),(-2.9,7.1,2.4),(-2.6,7.1,3.0)],[(-3.65,7.2,2.2),(-4.3,7.3,2.9),(-4.4,7.3,3.5)],[(-3.6,7.2,2.6),(-3.1,7.0,3.2),(-2.9,7.0,3.7)])];D=Dust(12,'#dcb78c')
        def frame(t): e=t/DUR;[D.put(i,(((i*1.7+1.5*t)%16)-8,3+(i%4)*1.7,.35),1.5,.16) for i in range(12)];camera((.9-.9*e,-3.9+.3*e,1.35),(-.35,3.2,.75),30,7,(0,1,.1))
    else:
        for i,x in enumerate((-6.6,-3.3,0,3.3,6.6)): silo((x,8.2+.5*abs(x)/3.3*-1,0),1.0,0)
        sandy(6,sun=(-7,-5,5.4),e=3.8,elev=7);[palm((x,y,0),4.6,i,1.15) for i,(x,y) in enumerate(((-9.4,10),(9.2,11),(-1.7,13),(5,13.5)))];rn=random.Random(5);SHV=[]
        for i,x in enumerate((-1.75,-.85,.05,.95,1.85,-1.3,-.4,.5,1.4)):
            g=empty((x,1.3+(.55 if i>4 else 0),0));
            for k in range(46): a=rn.uniform(0,6.28);q=.15*math.sqrt(rn.random());o=inst(E1[k%4],(q*math.cos(a),q*math.sin(a),0),a,rn.uniform(.92,1.05),g);o.rotation_euler=(-.42*q/.15*math.sin(a)*.6,.42*q/.15*math.cos(a)*.6,a)
            tube('tie',[(.19*math.cos(a),.19*math.sin(a),.50) for a in np.linspace(0,6.2832,20)],[.022,.022],ROPE(),g,0,0,na=8,n=50);SHV.append(g)
        A1=[Act(o) for o in ADV[1:3]];PM=[rpath((-5.6,4.4),(.95,0),1.05),rpath((-7.6,5.2),(.95,0),1.05)];[carried(a,.62) for a in A1]
        def frame(t): e=t/DUR;[go(a,P,t,R=CARRY*np.array([1,1,1,1,1,1,1,1,1,1,1,1])) for a,P in zip(A1,PM)];camera((-1.6+1.6*e,-4.0+.3*e,1.5),(.1,5,1.45),31,7,(0,1.4,.8))
elif SH in(237,217):
    # inside / in front of the granary
    if SH==237:
        sandy(6,sun=(-7,-5,5.4),e=3.8,elev=7);[silo((x,7.4,0),1.05) for x in(-4.2,0,4.2)];E1=[ear('#dca63c','#c99a48',.95,k,.16+.06*k) for k in range(3)];rn=random.Random(4);h_=lambda x,y:.85*np.exp(-(x*x/1.6+y*y/1.0));PX=[];v,f=iso(lambda P:ell(P,(0,1.4,0),(1.25,.95,.74)),(-1.6,.1,-.2),(1.6,2.7,1.),50);poly('mnd',v,f,plain('#c98f3c',.9,40,.8,.4,.02))
        for i in range(620): a=rn.uniform(0,6.28);q=1.55*math.sqrt(rn.random());x,y=q*math.cos(a),q*math.sin(a)*.75;o=inst(E1[i%3],(x+.0,y+1.4,h_(x,y)*.9),a,rn.uniform(.55,.75));o.rotation_euler=(rn.uniform(-.5,.5),1.25+rn.uniform(-.35,.3),a+rn.uniform(-.5,.5));PX.append(o)
        A1=[Act(o) for o in(ADV[2],ADV[0])];PM=[rpath((-5.4,3.9),(1.0,.05),1.05),rpath((5.6,4.8),(-1.0,.05),1.05)];[carried(a,.62) for a in A1];[palm((x,y,0),4.6,i,1.15) for i,(x,y) in enumerate(((-7.4,10),(7.4,10.5)))]
        def frame(t): e=t/DUR;[go(a,P,t,R=CARRY) for a,P in zip(A1,PM)];camera((.9-1.0*e,-2.9+.2*e,1.5),(0,3,.95),33,6,(0,1.2,.7))
    else:
        sandy(6,sun=(-7,-5,5.4),e=3.8,elev=7);[silo((x,y,0),1.05) for x,y in((-4.6,6.6),(-.4,7.4),(3.9,6.9),(8,8.5))];[palm((x,y,0),4.6,i,1.15) for i,(x,y) in enumerate(((-7.8,10),(6.4,11)))];[sackfull((x,y,0),s_,r_) for x,y,s_,r_ in((1.75,1.0,1.,.2),(2.35,1.25,1.,1.),(2.05,1.75,1.05,2.),(-2.6,2.0,1.,.4),(-3.2,1.7,1.,1.4))];sackfull((1.35,.25,0),.95,.3,open_=True);G=ekid();F_=Act(FATH);A1=[Act(o) for o in(ADV[1],ADV[2],ADV[3])];PM=[rpath((-5.0,3.9),(1.0,.10),1.05),rpath((-8.6,4.4),(1.0,.05),1.05),rpath((6.4,4.6),(-.95,.05),1.05)];[carried(a,.62) for a in A1[:2]]
        def frame(t):
            e=t/DUR;T1=3.6;k=sm(T1-.1,T1+.5,t);G.at(t,(.42,.0,0),-.72,yaw=-.22,pit=-.26,op=voice(SH,t,'B'),smile=.4,big=1.10,R=blend('rest','point',ges(t,.7,2.6),-1)*(1-k)+pose('chest',-1)*k,L=blend('rest','clasp',k,1),roll=.07*S5(t*.9));F_.at(t,(-.42,.14,0),.62,yaw=.28,pit=.20,op=voice(SH,t,'A'),smile=.3,L=blend('rest','chest',ges(t,T1,6.4),1),lean=.05,R='rest');[go(a,P,t,R=CARRY if i<2 else 'rest') for i,(a,P) in enumerate(zip(A1,PM))];camera((.25-.25*e,-4.5+.3*e,1.2),(.0,.3,.92),40,4.5,(0,0,.9))
elif SH in(216,238):
    if SH==216:
        ms=[smat(c,.95,2.2,.7,.04,.22) for c in('#8d7a64','#9b876e','#7f6e5a')];blocks(-4,4,0,3.6,3.4,(-.72,.72,0,2.42),.45,.5,3,ms);boxm((0,0,-.05),(8,8,.1),smat('#9a7d5e',.9,2.,.4,.03,.2),.01);D_R=pdoor((.72,3.40,0),1.44,2.40);D_R.scale=(-1,1,1);boxm((0,.4,3.66),(8.4,6.4,.1),ms[1],.01);[boxm((q*3.9,.5,1.8),(.3,6.4,3.6),ms[1],.02) for q in(-1,1)];world(14,230,.5);Lt('SUN',(-1.6,13,6.2),(0,2,0),6.,(1,.84,.56),.02);WL_=Lt('AREA',(0,5.4,2.4),(0,0,.6),10,(1,.86,.62),1.6);boxm((0,30,-.1),(60,53,.1),smat('#d8b184',.95,.5,.3,.05,.1),.01);[palm((x,y,0),4.4,i,1.) for i,(x,y) in enumerate(((-1.7,14),(1.9,18)))];Lt('AREA',(0,-2,2.6),(0,3,1),16,(.85,.75,.7),2.);RY=shaft((0,3.7,1.5),(0,-1.4,.5),.75,1.25,.30)
        def frame(t): e=t/DUR;k=sm(.15,1.75,t);D_R.rotation_euler=(0,0,1.75*k);WL_.data.energy=10+210*k;RY.color=(1,1,1,k);RY.hide_render=k<.03;camera((-.45+.35*e,-2.4+.6*e,1.45),(0,3.4,1.28),31,7,(0,3.4,1.2))
    else:
        hall(4);world(12,230,.5);Lt('SUN',(-5,16,7.5),(0,5,0),3.6,(1,.76,.46),.03);Lt('AREA',(-1,-2.6,3.4),(0,3,1),190,(1,.82,.62),3.);bd=plain('#7a4f2c',.6,10,.5);boxm((.55,1.05,.80),(1.7,.75,.09),bd,.03);boxm((.55,1.05,.88),(1.72,.40,.02),cloth('#2f6f86',1.6),.005);[boxm((.55+q*.72,1.05+p*.28,.39),(.09,.09,.78),bd,.02) for q in(-1,1) for p in(-1,1)];m,t_,b=nt('gold');b.inputs['Metallic'].default_value=1;b.inputs['Roughness'].default_value=.30;b.inputs['Base Color'].default_value=(.95,.68,.28,1);K=Act(PHR);G=[Act(GUARD),Act(ADV[0])];kg=empty((.62,.93,.915));kg.scale=(1.25,)*3
        tube('kr',[(.10*math.cos(a),.10*math.sin(a),0) for a in np.linspace(0,6.2832,26)],[.012,.012],m,kg,0,0,na=10,n=80)
        for a in(-2.1,-1.5,-.9):
            g=empty((.10*math.cos(a),.10*math.sin(a),0),kg);g.rotation_euler=(0,0,a+1.57);tube('kb',[(.035*math.sin(q),-.035+.035*math.cos(q),0) for q in np.linspace(0,6.2832,18)],[.009,.009],m,g,0,0,na=8,n=40);cyl((0,-.07,0),(0,-.27,0),.0115,m,par=g);[boxm(l,(.05,.022,.014),m,.003).__setattr__('parent',g) for l in((.028,-.255,0),(.024,-.215,0))]
        def frame(t): e=t/DUR;nd=.24*max(0,S5((t-.5)*4.2))*(1-sm(1.9,2.2,t))*(t>.5);K.at(t,(-.55,2.15,0),.28,pit=nd+.04,yaw=.12,smile=.7,happy=.35*sm(.8,1.4,t),L=blend('rest','offer',sm(.5,1.2,t),1),R='chest',big=1.05);G[0].at(t,(1.75,3.5,0),-.35,R='clasp',L='clasp');G[1].at(t,(-1.9,3.6,0),.4,R='clasp',L='clasp',pit=.05);camera((.45-.15*e,-1.3+.1*e,1.55-.1*e),(.10,1.7,1.08),36,4.5,(.0,1.5,1.0))
elif SH==218:
    sandy(6,sun=(-7,-6,5.4),e=3.8,elev=7,hy=0);palace((0,11,0),1.15,True);[palm((x,y,0),4.6,i,1.25) for i,(x,y) in enumerate(((-10,8.4),(10,8.4),(-13,10),(13.6,10)))];Q=Quad('camel',load=2);C=[Q]+[Quad('camel',src=Q) for _ in range(2)];G=[Act(GUARD),Act(GUARD)];v=.62;PC=[Path(lambda t,p=p:(p[0]+.10*sdist(t,v,3.7,1.8)[0]*p[2],p[1]+sdist(t,v,3.7,1.8)[0]),DUR+2,stride=1.25) for p in((-2.0,.2,1),(2.1,-.7,-1),(-.2,-3.1,0))];SP=[staff(0,0,-90) for _ in range(2)]
    def frame(t):
        e=t/DUR
        for q,P in zip(C,PC): qgo(q,P,t,yaw=.18*S5(t*.6+q.ph))
        for i,a in enumerate(G): a.at(t,((-1,1)[i]*1.95,8.9,0),(.25,-.25)[i],yaw=(.15,-.15)[i],pit=.05,R='clasp',L='clasp')
        camera((-5.6+1.4*e,-7.6+1.6*e,2.6+.3*e),(.1,6,2.4),30,9,(0,1,1.5))
elif SH in(219,239,225):
    if SH!=225:
        hall(4,back=False);wl=smat('#e0bd8e',.92,1.4,.3,.02,.14);boxm((0,7.,2.4),(9,.3,4.8),wl,.01);world(12,230,.45);Lt('SUN',(-5,-6,7.),(0,2,0),3.2,(1,.76,.46),.03);Lt('AREA',(1.6,-2.6,3.0),(0,2,.7),130,(1,.80,.56),2.4);HP=heap(1.9,1.35,900,5);HP.location=(-1.3,4.9,0);[sackfull((x,y,0),s_,r_) for x,y,s_,r_ in((1.6,3.4,1.05,.2),(2.3,3.7,1.,1.),(1.95,4.3,1.1,2.),(3.0,3.2,1.,2.6))]
    if SH==239:
        so=sackfull((2.75,.95,0),1.0,0,open_=True);FB=line(10);NJ=Nur((-1.85,1.05,1.10),.82,(1,.90,.68),1.15,95);PB=[(-1.12+.90*i,3.45) for i in range(5)]+[(-.72+.80*i,2.2-.05*i) for i in range(5)];PB[4]=(2.62,3.05);HP.location=(-1.5,5.8,0)
        def frame(t):
            e=t/DUR;NJ.at(t);k=sm(1.6,4.2,t)
            for i,(a,(x,y)) in enumerate(zip(FB,PB)): rz=-math.atan2(x+2.05,-(2.35-y))if 0 else math.atan2(-2.25-x,-(.2-y));rz=rz*.80;a.at(t,(x,y,0),rz,pit=.34-.30*k*(.6+.4*((i*7)%5)/4),smile=-.25+.75*k,R='clasp' if i%3 else 'chest',L='clasp' if i%3 else 'rest',big=1.+.06*k)
            camera((-1.0+.5*e,-3.0+.2*e,2.05),(.0,2.5,.95),30,8,(.6,2.2,1.))
    elif SH==219:
        so=sackfull((.10,1.25,0),1.05,0,open_=True);A1=Act(ADV[1]);A2=Act(ADV[2]);SC=lathe('scoop',[(0,.05,1),(.03,.15,1),(.12,.19,1),(.24,.20,1)],plain('#7a4f2c',.7,10,.6),na=48,nz=30,yr=1,thick=.014);sg=heap(.175,.05,60,8);sg.parent=SC;sg.location=(0,0,.17);b=grain1();GN=[inst(b,(0,0,-90),0,1.25) for _ in range(380)];rn=np.random.default_rng(5);GR_=rn.uniform(-1,1,(380,4))
        gh=[c for c in so.children_recursive if c.name.startswith('heap')]
        if SH==219: gh[0].parent.location.z=.30
        def frame(t):
            e=t/DUR;a=.35+sm(.1,.7,t)*1.45+.10*S5(t*3.1);px,py,pz=-.02,1.22,1.18;A1.at(t,(-.62,1.62,0),.62,pit=.32,yaw=.15,smile=.55,R=np.array([.27,-.13,.84,.10,-.36,.95,.6,-.6,.3,0,-.2,1.]),L=np.array([.28,-.12,.86,.20,-.38,1.0,-.2,-.8,.3,0,-.2,1.]),lean=.06);bpy.context.view_layer.update();h_=(A1.D['mitt'][0].matrix_world.translation+A1.D['mitt'][1].matrix_world.translation)/2;SC.location=h_+Vector((.02,-.06,-.02));SC.rotation_euler=(0,0,0);D_=Vector((.10,1.25,0))-Vector((h_.x,h_.y,0));ax=Vector((-D_.y,D_.x,0)).normalized();SC.rotation_mode='AXIS_ANGLE';SC.rotation_axis_angle=(a if a<1.95 else 1.95,*ax);bpy.context.view_layer.update();lip=SC.matrix_world@Vector((0,0,.24));n_=D_.normalized();lip=lip+Vector((0,0,-.17))*math.sin(min(a,1.57));sg.scale=(1,1,1) if t<.3 else (max(.05,1-t/DUR*.6),)*3
            zt=(.88 if SH==219 else .84);top=(.36+.26*sm(.5,DUR,t) if SH==219 else .62);gh[0].parent.location.z=top-.09 if SH==219 else .535;tgt=Vector((.10,1.25,top))
            for i,(o,g) in enumerate(zip(GN,GR_)):
                T_=.42;q=((t/T_)+i/380)%1;al=t>.55+.1*g[3]
                if not al: o.location=(0,0,-90);continue
                p=lip.lerp(tgt,q);p.z=lip.z+(tgt.z-lip.z)*(.25*q+.75*q*q);w=.035+.055*q;o.location=(p.x+g[0]*w,p.y+g[1]*w,p.z+.02*g[2]);o.rotation_euler=(g[2]*6+t*9,g[3]*6+t*7,0)
            A2.at(t,(1.25,2.3,0),-.55,pit=.20,yaw=-.25,smile=.5,R='clasp',L='clasp')
            if SH==219: camera((.75-.35*e,-1.55+.2*e,1.35),(-.12,1.3,.95),36,3.5,(.05,1.2,.8))
            else: camera((-.9+1.2*e,-2.6-.3*e,1.6+.1*e),(.05,2.4,1.05),31,6,(0,1.6,.8))
    else:
        sandy(6,sun=(-7,-3,4.2),e=3.9,elev=6,sc=(1,.66,.40),hy=0);palace((-4,24,0),1.15,True);[palm((x,y,0),4.6,i,1.2) for i,(x,y) in enumerate(((-13,18),(6.4,20),(9.6,17)))];hills(smat('#a47c5e',.95,.4,.6,.4,.25),6,60,130,110,20);[sackfull((x,y,0),s_,r_) for x,y,s_,r_ in((1.75,.5,1.,.2),(2.4,.9,1.,1.),(2.0,1.35,1.05,2.))];sackfull((1.15,.05,0),.95,.3,open_=True);Q=Quad('camel');C=[Q]+[Quad('camel',src=Q) for _ in range(3)];M=[Act(CARV),Act(CARV2)];PC=[rpath((-.4+3.3*i,5.2-.5*i),(-.92,-.10),1.4) for i in range(4)];PM=[rpath((-2.4,5.2),(-.92,-.10),1.05),rpath((4.4,3.4),(-.92,-.10),1.05)]
        def frame(t): e=t/DUR;[qgo(q,P,t,yaw=.12*S5(t*.6+q.ph)) for q,P in zip(C,PC)];[go(a,P,t) for a,P in zip(M,PM)];camera((-1.0+1.2*e,-4.4+.2*e,1.55),(.2,5,1.55),32,7,(.8,1.5,.9))
elif SH==220:
    room(win=(-.9,.9,1.05,2.35));world(10,230,.6);Lt('SUN',(-2.4,12,5.8),(.1,2.6,.6),3.6,(1,.80,.50),.03);bd=plain('#6b4527',.75,10,.5);boxm((.05,2.6,.66),(1.5,.85,.10),bd,.03);[boxm((.05+q*.62,2.6+p*.3,.31),(.09,.09,.62),bd,.02) for q in(-1,1) for p in(-1,1)];sh=shirt();sh.location=(.05,2.55,.71);RY=shaft((-1.0,5.1,2.5),(.35,2.0,.4),.40,.70,.28);Lt('AREA',(1.6,-1.2,2.4),(0,2.6,.7),32,(1,.80,.60),1.4);cu=[Curtain(-1.35,-.45,4.50,.45,2.5,'#c98a5a'),Curtain(1.35,.45,4.50,.45,2.5,'#c98a5a',1.4)]
    def frame(t): e=t/DUR;[c.at(t,.5) for c in cu];camera((.55-.35*e,.35+.30*e,1.62),(.05,2.62,.80),40,4,(.05,2.45,.85))
elif SH==241:
    # the dim, blurred room slowly becomes bright and clear
    room(win=(-.9,.9,1.05,2.35));bg,_=world(10,230,.06);SU=Lt('SUN',(-2.4,12,5.8),(.1,2.6,.6),0,(1,.80,.50),.03);A_=Lt('AREA',(1.0,-1.4,2.5),(0,3,.9),0,(1,.84,.64),1.8);carpet(0,2.5,3.0,2.0);bd=plain('#6b4527',.75,10,.5);boxm((.9,2.9,.40),(.9,.7,.09),bd,.03);[boxm((.9+q*.36,2.9+p*.26,.18),(.08,.08,.36),bd,.02) for q in(-1,1) for p in(-1,1)];sh=shirt();sh.location=(.9,2.88,.445);cu=[Curtain(-1.35,-.45,4.50,.45,2.5,'#c98a5a'),Curtain(1.35,.45,4.50,.45,2.5,'#c98a5a',1.4)];pt=lathe('pt',[(0,.16,1),(.1,.26,1),(.35,.32,1),(.55,.20,1),(.62,.14,1),(.68,.18,1)],plain('#a8552f',.7,14,.35),na=64,nz=50,yr=1,thick=.015);pt.location=(-1.7,3.6,0);T=tree(smat('#5f8a3c',.7,4,.2,.02,.3),smat('#6b4a30'),4,2600);T.location=(1.2,10,-.4);field(lambda x,y:0*x-.4,-30,30,6,60,8,8,smat('#b7a86a',.95,1.6,.5,.06,.2));flowers(30,(-3,3,6.4,9),('#e58fa6','#f3d06a'),lambda x,y:0*x-.4)
    for i in range(5): a=i*1.25;ball((-1.7+.10*math.cos(a),3.6+.10*math.sin(a),.98+.05*(i%2)),.09,smat(('#e58fa6','#f3d06a','#ffffff')[i%3],.6,30,.1,.002,.1),(1,1,.7),None,2);cyl((-1.7+.04*math.cos(a),3.6+.04*math.sin(a),.5),(-1.7+.10*math.cos(a),3.6+.10*math.sin(a),.96),.010,smat('#5d8a35'))
    RY=shaft((-1.0,5.1,2.5),(.5,2.0,.4),.40,.70,.24)
    NY=Nur((-.35,2.75,.80),.95,(1,.80,.46),1.,30);MO=Mother();FB=Act(BRO[3])
    def frame(t):
        e=t/DUR;k=sm(.8,4.0,t);NY.at(t,a=.30+.70*k,r=.70+.35*k);MO.at(t,(-1.35,3.0,0),.55,yaw=.15,pit=.10,smile=-.1+.9*k,happy=.45*sm(3.2,4.,t),R=blend('clasp','chest',sm(1.6,2.4,t),-1),L=blend('clasp','chest',sm(1.6,2.4,t),1));FB.at(t,(1.65,2.55,0),-.75,yaw=-.15,pit=.12,smile=.1+.7*k,R='chest',L='rest');[c.at(t,.6) for c in cu];bg.inputs[1].default_value=.16+.44*k;SU.data.energy=.3+4.2*k;A_.data.energy=11+75*k;RY.color=(1,1,1,k);RY.hide_render=k<.03;camera((-.2+.3*e,-1.7+.5*e,1.45),(.05,3.4,1.15),30,.50*(14**k),(0,-1.1+4.1*k,1.4))
elif SH==242:
    H=dunes(6,1.3,8.);sandy(6,H=H,sun=(-9,3,2.8),e=4.2,elev=4,sc=(1,.62,.36),amb=.32);Lt('AREA',(5,-6,5),(0,3,1),330,(1,.82,.68),5);lithouse((3.4,11,0),1.1,20);house(-4.4,13,3.,2.3,.35,0);house(9.2,13.4,3.1,2.4,-.4,2);[palm((x,y,float(H(x,y))),4.4,i,1.05) for i,(x,y) in enumerate(((.2,13),(6.6,14.4),(-7.6,14)))];Q=Quad('camel');C=[Q,Quad('camel',src=Q)];PC=[Path(lambda t,p=p:(p[0]+.42*t,p[1]+1.05*t),DUR+1,stride=1.45) for p in((-2.4,-1.6),(-.6,-4.0))];B0=Bird(1.);B=[B0]+[Bird(.85+.04*i,B0) for i in range(6)]
    def frame(t):
        e=t/DUR
        for q,P in zip(C,PC): (x,y),h,w=P(t);q.at(t,(x,y,float(H(x,y))),h,walk=w)
        for i,b in enumerate(B): b.at(t,(-3+1.4*i+.8*t,14+(i%3),6.3+.4*S5(i*2.+t)+.3*(i%2)),1.9,pit=.04)
        camera((-6.6+.7*e,-3.6+2.6*e,1.8+.35*e),(.9,7,1.95),32,8,(-1.4,2,1.5))
elif SH==221:
    sandy(6,H=lambda x,y:.05*noise2(np.asarray(x,float),np.asarray(y,float),1.7,4),amb=0,hy=0,col='#a08a6e');nightset(1.0,.8);palace((0,26,0),1.2,True);Lt('POINT',(0,21,2.4),(0,0,0),420,(1,.62,.30),.6);[palm((x,y,0),4.6,i,1.25) for i,(x,y) in enumerate(((-10,23),(10,23),(-14.5,25),(15,25)))];HV=Heaven((0,95,35),1.75);FB=line();MO=Mother();NY=Nur((-.45,2.2,.85),.75,(1,.80,.46),1.,60);NJ=Nur((.55,2.2,.88),.75,(1,.93,.78),1.,60);AN=[math.radians(q) for q in(196,180,165,150,136,-16,0,15,30,44,122)];PB=[(-4.5+.62*i,1.3+.62*i) for i in range(5)]+[(4.7-.56*i,1.2+.56*i) for i in range(5)]+[(-1.25,3.0)];Lt('AREA',(0,-8,4.),(0,1,.8),210,(.70,.76,1),5.)
    def frame(t):
        NY.at(t);NJ.at(t)
        up=lambda q:sm(1.7,2.9,t+.12*(q%5))
        for i,(a,(x,y)) in enumerate(zip(FB,PB)): k=up(i);rz=math.atan2(-x*.9,(y-.9));a.at(t,(x,y,0),rz,pit=-.02-.26*k,yaw=.12*S5(i*2.+t*.5),smile=.7,happy=.35*(1-k)*(i%2),big=1.04,R='chest' if i%3==0 else 'clasp' if i%3==1 else 'rest',L='clasp' if i%3==1 else 'rest')
        k=up(2);MO.at(t,(1.55,3.3,0),-.62,pit=-.02-.26*k,yaw=.08*S5(t*.6),smile=.75,happy=.4*(1-k),R='clasp',L='clasp')
        e=sm(1.0,4.4,t);HV.at(t,sm(2.2,5.2,t),sm(-.4,1.0,t));camera((0.,-6.5-2.4*e,1.75+.3*e),(0,26,1.0+7.6*e),27,9+20*e,(0,2.2+20*e,1.2))
elif SH==222:
    hall(4);world(12,230,.5);Lt('SUN',(-5,16,7.5),(0,5,0),3.6,(1,.76,.46),.03);Lt('AREA',(-1,-2.6,3.4),(0,3,1),190,(1,.82,.62),3.);G=ekid();F_=Act(FATH);boxm((-1.9,2.7,.3),(.01,.01,.01),wood,.001);so=sackfull((1.55,2.2,0),1.,.3,open_=True);sackfull((2.15,2.6,0),1.,.9)
    def frame(t): e=t/DUR;k=ges(t,.6,2.9);G.at(t,(.40,1.5,0),-.12,yaw=.05,smile=.6,happy=.0,big=1.12,R=blend('rest','chest',k,-1),roll=.13*sm(.5,1.1,t),pit=-.05);F_.at(t,(-.45,1.72,0),.22,yaw=.10,pit=.06,smile=.6,L=blend('rest','open',k,1));camera((.0,-2.7+.4*e,1.25),(.05,1.6,1.02),38,5,(0,1.6,1))
elif SH==226:
    H=dunes(9,2.4,4.,(0,-9));sd=sandy(9,H=H,col='#c98f5e',sun=(-3,14,2.6),e=4.6,elev=2.5,sc=(1,.52,.26),amb=.40,hc='#9a6a52',mx=20,hy=60);Lt('AREA',(-4,-14,8),(0,2,1),900,(1,.72,.56),8);SUN_=ball((-7,120,11.5),6.,emat((1,.50,.18),5.),(1,1,1),None,4);SUN_.visible_shadow=False;hl=Star((-7,122,11.5),34,(1,.45,.18),1.2);Q=Quad('camel');C=[Q]+[Quad('camel',src=Q) for _ in range(4)];M=[Act(CARV),Act(CARV2),Act(CARV3)];v=.88;PC=[Path(lambda t,p=p:(p-v*t,6.4+.5*S5((p-v*t)*.25)),DUR+1,stride=1.4) for p in[1.6+3.6*i for i in range(5)]];PM=[Path(lambda t,p=p:(p-v*t,6.0+.5*S5((p-v*t)*.25)),DUR+1,stride=1.05) for p in(-.6,8.4,12.2)]
    def frame(t):
        e=t/DUR;hl.at(t)
        for q,P in zip(C,PC): (x,y),h,w=P(t);hz=float(H(x,y));q.at(t,(x,y,hz),h,walk=w,yaw=.08*S5(t*.6+q.ph));q.g.rotation_euler[0]=-math.atan2(float(H(x-.7,y))-float(H(x+.7,y)),1.4)*.8
        for i,(a,P) in enumerate(zip(M,PM)): (x,y),h,w=P(t);W=ges(t,DUR-3.4,DUR+2) if i==0 else 0;wv=pose('raise',1)+np.array([0,0,0,.09*S5(t*8),0,0]+[0]*6);a.at(t,(x,y,float(H(x,y))),h,walk=w,yaw=.75*W,happy=.6*W,smile=.7,L=None if W<.02 else pose('rest',1)*(1-W)+wv*W)
        camera((-1.2+1.2*e,-6.4-2.4*e,2.6+1.0*e),(-1.,7,3.7+.4*e),34,11,(0,6,1.5))
r=S.render;r.engine='CYCLES';cy=S.cycles;cy.device='CPU';cy.samples=int(os.environ.get('SPP',4));cy.use_adaptive_sampling=True;cy.adaptive_threshold=.05;cy.max_bounces=4;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.denoising_prefilter='FAST';cy.seed=3
r.resolution_x=int(os.environ.get('W',960));r.resolution_y=r.resolution_x*9//16;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.08;r.image_settings.file_format='PNG';r.use_persistent_data=True;r.threads_mode='FIXED';r.threads=int(os.environ.get('TH',2))
FPS=float(os.environ.get('FPS',12));D_='f%02d'%SH
finish(SH);cy.use_light_tree=False;cy.max_bounces=3;cy.diffuse_bounces=2;cy.glossy_bounces=1;cy.transmission_bounces=1;cy.transparent_max_bounces=(24 if 1 else 4)
if A[1]=='steps':
    import pickle;LOGGING[0]=True;C_=[];ids={}
    for q in range(int(DUR*50)):
        i0=len(LOG);frame(q/50);C_.append((q/50,tuple(co.location),tuple(co.matrix_world.to_3x3().col[0])))
    pickle.dump(([(t,ids.setdefault(k,len(ids)),*r_) for t,k,*r_ in LOG],C_),open(f'ep3/steps_{SH:02d}.pkl','wb'));json.dump(ELS,open(f'ep3/els_{SH}.json','w'));print('logged',len(LOG));sys.exit()
if A[1]=='still': lst=[(f'ep3/v/s_{SH:02d}_{i}.png',float(t)) for i,t in enumerate(A[2:])]
else: os.makedirs(D_,exist_ok=True);n=int(round(DUR*FPS))+1;CUT=json.load(open('cut.json')).get(str(SH),[0,DUR]) if False else [0,DUR];lst=[(f'{D_}/{i:04d}.png',i/FPS) for i in range(int(A[2]),n,int(A[3])) if CUT[0]-1.01/FPS<=i/FPS<=CUT[1]+1.01/FPS]
_c0=camera;_fr=[None]
FRAME=''
for fn,t in lst:
    if A[1]!='still' and os.path.exists(fn): continue
    t0=time.time();frame(t);[setattr(o,'rotation_euler',co.rotation_euler) for d_ in DUSTS for o in d_.o];_fr[0]=_fr[0] or (FRAME and frame_leaves(FRAME));r.filepath=os.path.abspath(fn)[:-4]+'_t.png';bpy.ops.render.render(write_still=True);os.replace(r.filepath,fn);print('F',fn,round(time.time()-t0,1),flush=True)
print('part done')
