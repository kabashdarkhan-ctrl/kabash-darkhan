# nur.py <shot> still <t> [t..]  |  nur.py <shot> part <k> <n>      env: FPS, W, SPP
import sys,os
A=sys.argv[1:];SH=int(A[0]);sys.argv=sys.argv[:1];exec(open('nur_lib.py').read())
import json
import json;DUR={s['n']:s['dur'] for s in json.load(open('ep2w/nur_shots.json'))}.get(SH,5.);S5=math.sin;_z=np.load('ep2w/stems.npz');_env.update({k:_z[k] for k in _z.files})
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
# ---------- shots
if SH==102:
    sandy(4,mx=30,hy=46);kaaba((0,6,0),1.15);town(r0=13,r1=34,n=78,skip=lambda x,y:abs(x+1)<2.2 and y<0);C=[Act(o,(0,0,0)) for o in TOWN[:4]];PP=[cpath(5.2+.5*(i%2),i*1.57,.16) for i in range(4)]
    T=tree(smat('#5f8038',.7,4,.2,.02,.3),smat('#6b4a30'),4,1600);[clone(T,(x,y,0),x,s) for x,y,s in((-9,-3,1.2),(8.5,-2,1.35),(-11,12,1.3),(12,13,1.2))];T.location=(0,0,-90)
    def frame(t):
        e=sm(0,DUR,t)*.7+.3*t/DUR;[go(a,p,t) for a,p in zip(C,PP)];camera((-7+4*e,-30+13*e,15-7*e),(0,8,2.6-.4*e),33,16)
elif SH in(103,118):
    dawn=SH==118;sandy(4,amb=.30 if dawn else .36,sun=(-9,2,2.6) if dawn else (-7,-5,6),e=4.2 if dawn else 3.6,elev=4 if dawn else 8,sc=(1,.60,.34) if dawn else (1,.74,.46));kaaba((0,6,0),1.15);town(r0=15,r1=26,n=40,skip=lambda x,y:y<-1)
    if dawn: Lt('AREA',(5,-7,6),(0,5,2),420,(1,.80,.66),5)
    C=[Act(o,(0,0,0)) for o in TOWN]+([kid()] if not dawn else []);n=len(C);PP=[cpath(4.0+.75*(i%3),i*6.283/n+.3,.20 if not dawn else .14) for i in range(n)]
    if dawn: B0=Bird(1.);B=[B0]+[Bird(.8+.05*i,B0) for i in range(7)]
    def frame(t):
        e=t/DUR;[go(a,p,t,happy=.5 if dawn else 0) for a,p in zip(C,PP)]
        if dawn:
            for i,b in enumerate(B): a=i*.42+t*.55;b.at(t,(math.cos(a)*(6+i%3),6+math.sin(a)*(6+i%3),7.0+.5*math.sin(i*2.+t)),a+3.1416,roll=.25)
        camera((-3.4+1.6*e,-9.2+.6*e,2.0+.8*e) if not dawn else (3.6-1.6*e,-9.6-1.2*e,1.5+1.0*e),(0,6,2.35 if not dawn else 3.1),31,9,(0,2.5,1.4))
elif SH==104:
    gr,_=sandy(9,col='#a9a05e',hc='#7d8a55',mx=30);temple((0,9,0),1.);K=Act(KING,(0,0,0));S2=[Act(o,(0,0,0)) for o in TOWN[:2]]
    T=tree(smat('#4f7a38',.7,4,.2,.02,.3),smat('#6b4a30'),4,3200);[clone(T,(x,y,0),x,s) for x,y,s in((-9,7,1.8),(8.8,8,1.9),(-13,13,2.2),(12,16,2.),(-6.8,-1.5,1.1),(6.6,-1,1.15))];T.location=(0,0,-90);grass(260,(-9,9,-4,5),smat('#8aa04c',.8,9,.1,.01),avoid=lambda x,y,s=0:abs(x)<1.5);BN=[Banner((x,3.6,0),'#6b3f7a',3.4,1.0,ph=x) for x in(-3.4,3.4)]
    def frame(t):
        e=t/DUR;k=sm(3.4,4.4,t);K.at(t,(-.9,-1.6,0),3.1416-.35+.9*k,yaw=.2*k,R=blend('rest','offer',ges(t,4.6,7.2),-1),smile=.6);S2[0].at(t,(-2.7,-.4,0),2.5,L='offer');S2[1].at(t,(.9,-.2,0),-2.6,R='clasp',L='clasp',pit=.12);[b.at(t) for b in BN]
        camera((2.6-2.2*e,-8.6+.9*e,1.7+.5*e),(0,6,3.0+.2*e),30,9,(-.9,-1.6,1))
elif SH==105:
    sandy(6);kaaba((0,14,0),1.15);town(cx=0,cy=14,r0=10,r1=24,n=40,skip=lambda x,y:y<8 and abs(x)<8);C=[Act(ATA),Act(TOWN[2]),Act(TOWN[5]),kid(),Act(TOWN[0]),Act(TOWN[1])];P0=[(-.7,.3),(1.2,1.2),(-2.2,2.3),(.1,.5),(2.3,3.4),(-.4,3.9)];PP=[lpath(p,(.02*(i-2),.66)) for i,p in enumerate(P0)];rocks(26,(-8,8,-4,8),smat('#a98660',.95),(.05,.25),avoid=lambda x,y,s:abs(x)<3.3)
    def frame(t):
        e=t/DUR;[go(a,p,t,yaw=.35*S5(t*.7+i) if i in(1,4) else 0) for i,(a,p) in enumerate(zip(C,PP))];camera((-3.6+1.0*e,-4.6+3.2*e,1.5+.5*e),(.2,9,1.9),32,8,(0,2+3*e,1))
elif SH in(106,121):
    sky=SH==121;sandy(11,sun=(-9,3,3.2),e=4.0,elev=5,sc=(1,.58,.32),amb=.32,mx=30);B=base_soldiers(3)
    if not sky:
        Lt('AREA',(4,-6,5),(0,2,1),300,(1,.80,.66),4);F=[soldier(i,(x,1.4,0),0,hold=1) for i,x in enumerate((-2.0,-.7,.6,1.9))];R_=Ranks(B,np.arange(-9,9.1,1.25),np.arange(3.0,15,1.3));BN=[Banner((x,y,0),c,3.6,1.2,ph=x) for x,y,c in((-3.2,2.2,'#8c2f28'),(3.0,2.2,'#8c2f28'),(-6.5,6,'#c98a2e'),(6.4,6.5,'#c98a2e'),(0,9,'#8c2f28'))];K=Act(KING)
        for i,(x,y) in enumerate(((-9,11),(9.5,12),(-13,17),(13,18),(0,19))): cyl((x,y,0),(x,y,2.9),2.1,cloth(('#c9a77a','#b98a5c')[i%2],1.4),.05)
        def frame(t):
            e=t/DUR;g=ges(t,.6,3.6);K.at(t,(-.1,-1.5,0),3.1416+.5*S5(t*.3)-.25,R=blend('rest','raise',g,-1),pit=-.05);[a.at(t,pit=-.05) for a in F];R_.at(t);[b.at(t) for b in BN];camera((-2.9+2.4*e,-6.6-.6*e,2.0+1.6*e),(.1,3.5,1.6),32,9,(0,1,1.2))
    else:
        R_=Ranks(B,np.arange(-7,7.1,1.1),np.arange(-2,16,1.2),0);rr=random.Random(3);RN=Rain([(rr.uniform(-7,7),rr.uniform(-6,9),.05 if rr.random()<.6 else 1.75,rr.uniform(.5,DUR+.6)) for _ in range(110)],.17,10.5,36,.3,1.3);el=Elephant();BN=[Banner((x,y,0),'#8c2f28',3.6,1.2,ph=x) for x,y in((-7.6,-2),(7.6,-2),(-7.6,8),(7.6,8))];B0=Bird(1.);stones(B0,.06);V=[B0]+[Bird(random.uniform(.8,1.2),B0) for _ in range(25)];rn=random.Random(4);Q=[(rn.uniform(-9,9),rn.uniform(-16,-7),rn.uniform(9.6,13.5)) for _ in V]
        def frame(t):
            e=t/DUR;RN.at(t);ds,kw=sdist(t,.7,1.3,1.3);wk=min(1.,2*kw);R_.at(t,(0,-ds),walk=(ds/.70,wk),cover=lambda p:sm(1.7+2.2*p,2.3+2.2*p,t));el.at(t,(0,-4.6-ds,0),0,walk=(ds/1.2,1.2,wk),curl=.2);[b.at(t) for b in BN]
            for b,l in zip(V,Q): b.at(t,(l[0]+.5*S5(t+l[1]),l[1]+2.3*t-3,l[2]+.4*S5(t*1.3+l[0])),3.1416,pit=.1)
            camera((1.6,-24+1.5*e,14.5+1.5*e),(0,1,3.0+1.8*e),34,16)
elif SH==107:
    gr,_=sandy(11,sun=(-7,-4,5),e=3.6);B=base_soldiers(3);el=Elephant();v=.86;F=[soldier(i,hold=1+(i>3)) for i in range(6)];FP=[lpath((x,y),(0,-v)) for x,y in((-2.4,2.3),(2.5,2.0),(-3.9,3.4),(4.0,3.2),(-2.72,4.95),(3.28,4.95))];R_=Ranks(B,np.arange(-6,6.1,1.25),np.arange(5.4,16,1.3));BN=[Banner((x,y,0),'#8c2f28',3.6,1.2,ph=x) for x,y in((-3.0,4.6),(3.0,4.6),(0,8))];rocks(30,(-8,8,-14,8),smat('#a98660',.95),(.05,.28),avoid=lambda x,y,s:abs(x)<4.8);DU=Dust(14)
    def frame(t):
        y=3.2-v*t;w=(v*t/1.38,1.38,1.);el.at(t,(0,y,0),0,walk=w,yaw=.12*S5(t*.8),curl=.22+.18*S5(t*1.1));elog(el,t,w);[go(a,p,t) for a,p in zip(F,FP)];R_.at(t,(0,-v*t),walk=(v*t/.80,1.))
        for b,(x,yy) in zip(BN,((-3.0,4.6),(3.0,4.6),(0,8))): b.g.location=(x,yy-v*t,0);b.at(t)
        e=t/DUR;camera((-2.6+1.4*e,-6.3-v*.72*t,.75+.35*e),(0,y,1.75),33,8,(0,y-1.4,1.7))
        for i in range(14): q=(t*.45+i/14)%1;DU.put(i,((-1)**i*(.5+1.3*q+(i%5)*.35),y+1.2+q*2.2,.25+.6*q),.5+1.3*q,.34*math.sin(q*3.14))
elif SH==108:
    sandy(6);house(-4.2,3.2,3.4,2.9,.9,0);house(4.4,3.0,3.3,2.6,-.85,1);house(-4.8,-1.2,3.2,2.6,1.35,2);house(5.0,-1.2,3.2,3.0,-1.35,3);kaaba((0,20,0),1.15);town(cy=20,r0=9,r1=24,n=36,skip=lambda x,y:y<9 and abs(x)<9);C=[Act(o) for o in TOWN]
    pos=((-1.55,.7,.5),(-.35,1.35,.05),(1.25,.9,-.6));R1=lpath((1.95,4.6),(-.43,-1.05));R2=lpath((-1.0,5.2),(.0,-.5))
    def frame(t):
        e=t/DUR
        for i,(x,y,r) in enumerate(pos): C[i].at(t,(x,y,0),r+.12*S5(t*.8+i),yaw=(.5,-.5,.45)[i]*S5(t*1.1+i),pit=.05,smile=-.55,R=('chest','clasp','open')[i],L=('rest','clasp','chest')[i],op=.25*max(0,S5(t*7+i*2))*(int(t/1.3)%3==i),big=1.08)
        go(C[3],R1,t,smile=-.5);go(C[4],R2,t,smile=-.5,yaw=.3);C[5].at(t,(3.0,1.9,0),-.7,yaw=.4*S5(t),smile=-.5,R='chest');camera((-.9+.7*e,-4.4+.5*e,1.45),(0,2,1.05),35,6,(0,1,1))
elif SH in(109,119,120,113,110,124):
    G=kid();A_=Grand(ATA)
    if SH==109:
        sandy(6);house(-2.6,3.3,3.6,2.9,.25,0);house(2.9,4.4,3.2,2.5,-.3,2);kaaba((8.5,24,0),1.15);town(cx=8,cy=24,r0=9,r1=24,n=30,skip=lambda x,y:y<12);T=tree(smat('#5f8038',.7,4,.2,.02,.3),smat('#6b4a30'),4,3200);T.location=(3.4,1.6,0)
        def frame(t):
            e=t/DUR;k=sm(2.9,3.6,t);G.at(t,(.34,.05,0),-.75,yaw=-.25,pit=-.26,smile=-.45+.9*sm(5,6.2,t),op=voice(SH,t,'A'),R=blend('chest','clasp',k,-1),L='clasp',big=1.08);A_.at(t,(-.42,.12,0),.62,yaw=.30,pit=.20,op=voice(SH,t,'B'),smile=.55,L=blend('rest','chest',ges(t,3.4,7.0),1),lean=.05);camera((.15-.25*e,-4.5+.35*e,1.15),(-.05,.1,.92),42,4,(0,0,.9))
    elif SH in(119,120):
        sandy(4,amb=.32,sun=(-9,-3,3.6),e=4.0,elev=5,sc=(1,.62,.36));kaaba((2.6,11,0),1.15);town(cx=2.6,cy=11,r0=13,r1=26,n=36,skip=lambda x,y:y<3);C=[Act(o) for o in (TOWN[:3] if SH==119 else TOWN[1:2])];PP=[cpath(4.2,i*2.1+.45 if SH==119 else 4.4,.18,(2.6,11)) for i in range(3)]
        def frame(t):
            e=t/DUR;[go(a,p,t) for a,p in zip(C,PP)]
            if SH==119:
                j,sq_=hop(t,.25,5);G.at(t,(.0,-.05,j),sq=sq_,rz=-.3-.5*sm(2.5,3.2,t),yaw=.25,pit=-.18,happy=.7,op=voice(SH,t,'A'),R=blend('rest','raise',ges(t,.3,2.4),-1));A_.at(t,(-.82,.15,0),.45,yaw=.22,pit=.12,op=voice(SH,t,'B'),happy=.6*sm(2.5,3,t),L=blend('rest','chest',sm(2.6,3.2,t),1));camera((-.35+.3*e,-3.5,1.0),(.25,1,1.05),36,5,(-.2,0,.9))
            else: G.at(t,(-.42,-.1,0),.12,yaw=.12*S5(t*.9),pit=-.12,roll=.10,R=blend('rest','eye',ges(t,.4,3.4)*.0,-1),L=blend('rest','chest',sm(.3,.9,t),1),smile=.35,big=1.1);A_.at(t,(-1.25,.2,0),.35,yaw=.28,pit=.1,smile=.6);camera((-.35,-4.0+.4*e,1.05),(-.15,1,1.05),36,5,(-.4,0,.8))
    elif SH in(110,113):
        fg=lambda x,y:-15*np.clip((np.asarray(y,float)-2.4)/7,0,1)**1.4+.10*noise2(np.asarray(x,float),np.asarray(y,float),1.5,4)+.35*np.clip(np.abs(np.asarray(x,float))-4,0,5);rk=smat('#a8805d',.95,1.4,.7,.10,.25);field(fg,-14,14,-9,11,240,190,rk);sandy(6,H=lambda x,y:0*np.asarray(x,float)-15,hy=0);bpy.data.objects['far'].location=(0,0,-15);h_=hills(smat('#a47c5e',.95,.4,.6,.4,.25),7,70,150,120,26);h_.location=(0,0,-15);rocks(34,(-6,6,-5,2.6),rk,(.06,.4),fg,avoid=lambda x,y,s:abs(x)<3.1 and y>-4)
        if SH==110:
            kaaba((-8,34,-15),1.3);town(cx=-8,cy=34,r0=10,r1=26,n=60,z=-15);C=[Act(o) for o in TOWN[:4]];PW=Path(lambda t:(4.0-.42*sdist(t,1.,2.6,1.2)[0],-5.0+1.75*sdist(t,1.,2.6,1.2)[0]),DUR+1,stride=1.1);pos=((-1.75,.9,3.0),(-.65,1.3,3.14),(1.95,1.25,3.3))
            def frame(t):
                e=t/DUR
                for i,(x,y,r) in enumerate(pos): k=sm(.3+.25*i,1.3+.25*i,t);C[i].at(t,(x,y,float(fg(x,y))),r,R=blend('rest','dua',k,-1),L=blend('rest','dua',k,1),pit=-.12*k)
                k=sm(.9,1.9,t);G.at(t,(.35,1.0,float(fg(.35,1.0))),3.2,R=blend('rest','dua',k,-1),L=blend('rest','dua',k,1),pit=-.16*k);A_.at(t,(1.0-.12,.75,float(fg(.9,.75))),3.1,R=blend('rest','dua',k,-1),L=blend('rest','dua',k,1),pit=-.12*k)
                (x,y),h,w=PW(t);C[3].at(t,(x-.2,y,float(fg(x-.2,y))),h,walk=w,run=.85);camera((-2.4+1.6*e,-5.2+.5*e,3.1+.3*e),(.1,9,-2.0),30,9,(0,1,1))
        else:
            B0=Bird(1.);stones(B0,.05);V=[B0]+[Bird(random.uniform(.85,1.2),B0) for _ in range(15)];rn=random.Random(3);Q=[(rn.uniform(-5,6),rn.uniform(5,16),rn.uniform(4.2,8.5)) for _ in V]
            def frame(t):
                e=t/DUR;g=ges(t,.35,3.2);G.at(t,(.25,.0,float(fg(.25,0))+hop(t,.5,3)[0]),2.25,sq=hop(t,.5,3)[1],yaw=.35,pit=-.30,op=voice(SH,t,'A'),R=blend('rest','raise',g,-1),big=1.15);A_.at(t,(-.62,.25,float(fg(-.62,.25))),2.5-.0*t,yaw=-.2,pit=-.28,big=1.08,L=blend('rest','eye',sm(.8,1.6,t),1))
                for b,l in zip(V,Q): b.at(t,(l[0]-3.2+2.1*t,l[1],l[2]+.3*S5(t*1.4+l[0])),1.5708,pit=.05)
                camera((1.9-.2*e,-3.3,1.0),(-.15,1.4,1.75+.25*e),33,6,(0,0,1))
    elif SH==124:
        sandy(4,amb=.34,sun=(-7,-5,4.6),e=3.8,elev=6,sc=(1,.68,.42));el=Elephant(.92);B0=Bird(.95);town(cx=-9,cy=30,r0=5,r1=26,n=36,skip=lambda x,y:y<17);T=tree(smat('#5f8038',.7,4,.2,.02,.3),smat('#6b4a30'),4,4200,);T.location=(4.6,4.2,0);T.scale=(1.6,)*3;grass(120,(-6,7,-2,6),smat('#8aa04c',.8,9,.1,.01),avoid=lambda x,y,s=0:abs(x)<2.6 and y<3);flowers(40,(-5,5,-1.6,4),('#e58fa6','#f3d06a','#ffffff'),avoid=lambda x,y,s=0:abs(x)<2.5)
        def frame(t):
            e=t/DUR;w=t>DUR-3.4;W=ges(t,DUR-3.2,DUR+2);el.at(t,(1.35,1.3,0),-.42,yaw=.12*S5(t*.6),curl=.30+.52*W+.10*S5(t*5)*W);wv=lambda q:pose('raise',q)+np.array([0,0,0,.09*S5(t*8),0,0]+[0]*6)
            G.at(t,(-.42,-.35,0),.05,yaw=.1*S5(t*.7),happy=.75*W,R=pose('rest',-1)*(1-W)+wv(-1)*W,smile=.7);A_.at(t,(-1.25,-.05,0),.25,yaw=.1,L=pose('rest',1)*(1-W)+wv(1)*W,smile=.7,happy=.5*W);k=sm(1.0,3.0,t);x,y,z=-3+3.35*k,-1.4+1.0*k,2.7-1.12*k+.0;B0.at(t,(-.42+3*(1-k)*-1,-.33-.4*(1-k),1.27+1.4*(1-k)),.1-1.3*(1-k),fl=1-sm(2.7,3.1,t),fold=sm(2.8,3.2,t),pit=-.05*k)
            camera((-.15+.2*e,-5.7+.5*e,1.45),(.15,1,1.38),36,7,(-.3,-.2,1.1))
elif SH in(111,112):
    sandy(11,sun=(-7,-5,5),e=3.6);B=base_soldiers(2);el=Elephant();S1=soldier(0,spear=False);S2=soldier(1,hold=1);R_=Ranks(B,np.arange(-6.5,7.1,1.25),np.arange(6.5,14,1.3));BN=[Banner((x,5.6,0),'#8c2f28',3.6,1.2,ph=x) for x in(-3.4,3.6)];DU=Dust(8);rocks(24,(-8,8,-4,6),smat('#a98660',.95),(.05,.28),avoid=lambda x,y,s:abs(x)<4)
    if SH==111:
        def frame(t):
            e=t/DUR;v=.80;ds,kw=sdist(t,v,1.7,1.0);rm=1.76-ds;y=.44+.94*rm;K_=sm(2.55,4.35,t);w=(ds/1.30,1.30,min(1.,2*kw));tr=.10*sm(6.1,6.5,t)*(1-sm(6.6,7.0,t))+.10*sm(7.4,7.7,t)*(1-sm(7.8,8.2,t));el.at(t,(.343*rm,y,0),-.35,kneel=max(0,K_-tr*1.6),walk=w,curl=.16+.56*K_+.10*S5(t*1.2),yaw=.10*S5(t*.7),pit=.05*K_);elog(el,t,w)
            g=max(ges(t,5.7,6.7,.3,.3),ges(t,7.3,8.2,.3,.4));S1.at(t,(-2.0,.1,0),1.05,op=voice(SH,t,'C'),R=blend('fwd','raise',g,-1),L=blend('rest','open',sm(4,4.5,t),1),lean=.10*g,smile=-.35,big=1.08,yaw=.1);k=sm(3.3,4.2,t);S2.at(t,(2.55,1.0,0),-.75,L=blend('rest','open',k,1),pit=.10*k,big=1+.12*k,smile=-.1,yaw=-.2);R_.at(t,(0,rm),walk=(ds/.77,min(1.,2*kw)))
            for b in BN: b.g.location.y=5.6+rm;b.at(t)
            for i in range(8): q=(t-3.1-i*.09)/1.7;DU.put(i,((-1)**i*(.8+1.2*q),y-.6+.4*(i%3),.2+.4*q),.5+1.0*max(0,q),.42*math.sin(min(1,max(0,q))*3.14))
            camera((-1.5+1.2*e,-7.0+.7*e,1.55-.1*e),(-.15,.4,1.35),34,8,(0,-.6,1.4))
    else:
        E1,E2=1.85,3.1
        def frame(t):
            # turned to the side it walks at once; turned back to Makkah it kneels again
            e=t/DUR;r0,r1=1.35,-.30;k=sm(E1,E2,t);rz=r0*(1-k)+r1*k;ds,kw=sdist(t,.7125,1.35,1.0);tn=sm(E1-.25,E2+.15,t);bp=min(1.,4*tn*(1-tn)*1.6);w=(ds/1.25+1.0*tn,1.25*kw+.40*(1-kw),max(min(1.,2*kw),bp));K_=sm(3.3,4.95,t);el.at(t,(-1.1+.976*ds,1.55-.22*ds,0),rz,walk=w,kneel=K_,curl=.16+.56*K_+.08*S5(t*1.3),yaw=.08*S5(t));elog(el,t,w)
            g=ges(t,5.0,6.9);S1.at(t,(-2.35,-.35,0),.55-.5*sm(4.6,5.2,t),op=voice(SH,t,'C'),R=blend('rest','open',g,-1),L=blend('rest','open',g,1),yaw=.45-.4*sm(5.8,6.2,t),big=1.1,smile=.0,roll=.05*g);S2.at(t,(2.75,.7,0),-.6,yaw=-.35,R='chest' if t>4 else 'rest',big=1.08,smile=-.1);R_.at(t);[b.at(t) for b in BN]
            for i in range(8): q=(t-3.9-i*.09)/1.7;DU.put(i,(.3+(-1)**i*(.8+1.2*q),.6+.4*(i%3),.2+.4*q),.5+1.0*max(0,q),.40*math.sin(min(1,max(0,q))*3.14))
            camera((.9-.9*e,-7.0+.4*e,1.6),(0,.5,1.3),34,8,(0,-.4,1.3))
elif SH==130:
    # cover picture: room for the title on the left
    sandy(11,sun=(-7,-5,4.6),e=3.8,elev=6,sc=(1,.68,.42));B=base_soldiers(3);R_=Ranks(B,np.arange(-9,10,1.25),np.arange(7,17,1.3));BN=[Banner((x,6.4,0),'#8c2f28',3.6,1.2,ph=x) for x in(-1.2,5.6)];el=Elephant();G=kid();B0=Bird(1.);rn=random.Random(9);V=[B0]+[Bird(rn.uniform(.9,1.3),B0) for _ in range(20)];Q=[(rn.uniform(.6,7),rn.uniform(4,12),rn.uniform(4.9,7.6)) for _ in V]
    def frame(t):
        el.at(t,(2.0,1.2,0),-.35,curl=.75,walk=0);G.at(t,(.35,-.7,0),.1,happy=.6,smile=.7,R=pose('raise',-1),big=1.1);R_.at(t);[b.at(t) for b in BN]
        for b,l in zip(V,Q): b.at(t,l,-.4,pit=.06)
        B0.at(t,(.62,-.6,2.45),-.25,pit=-.1);camera((-.55,-7.5,1.5),(-.55,1,1.62),36,8,(.8,0,1.2))
elif SH==114:
    sandy(6,sun=(-9,3,3.6),e=4.0,elev=6,sc=(1,.62,.36),amb=.36,mx=34);Lt('AREA',(4,-8,6),(0,10,8),900,(1,.82,.70),7);B0=Bird(1.);stones(B0,.055);rn=random.Random(6);V=[];Q=[]
    for g_ in range(7):
        cx,cy,cz=rn.uniform(-15,13),rn.uniform(9,34),rn.uniform(6.2,14)
        for j in range(16): V.append(B0 if not V else Bird(rn.uniform(.95,1.35),B0));Q.append((cx+rn.gauss(0,1.9),cy+rn.gauss(0,1.8),cz+rn.gauss(0,.8),g_*.4))
    def frame(t):
        e=t/DUR
        for b,(x,y,z,d) in zip(V,Q): b.at(t,(x*(1-.12*e)+.4*S5(t*.9+y),y+8-3.6*t,z+.35*S5(t*1.2+x)-.25*t),.0+.12*S5(t*.5+d),pit=.06,roll=.12*S5(t*.8+x))
        camera((.6-.8*e,-8,1.8),(0,12,7.4+.4*e),30,14,(0,14,8))
elif SH==115:
    sandy(11,sun=(-6,-6,6),e=3.6,amb=.40);B=base_soldiers(3);R_=Ranks(B,np.arange(-9,9.1,1.3),np.arange(3.4,19,1.4));BN=[Banner((x,y,0),'#8c2f28',3.6,1.2,ph=x) for x,y in((-4.6,2.7),(4.9,2.9),(0,9))];H_=Bird(1.);P_=stones(H_,.055);rn=random.Random(8);CUT_=2.0
    FS=[(-2.55,.35),(-1.25,1.25),(.05,.15),(1.45,1.1),(2.75,.30)];F=[soldier(i,spear=False) for i in range(5)];V=[Bird(rn.uniform(.95,1.25),H_) for _ in range(26)];VP=[(rn.uniform(-6,6),rn.uniform(.5,13),rn.uniform(4.3,6.6)) for _ in V];VA=[(rn.uniform(-6,6),rn.uniform(2.6,13),rn.uniform(5.0,8.6)) for _ in V]
    hit=[(x+rn.uniform(-.08,.08),y-.05,1.93,CUT_+.55+.5*i*1.0+rn.uniform(0,.2)) for i,(x,y) in enumerate(FS)]
    RN=Rain(hit+[(rn.uniform(-4.2,4.4),rn.uniform(-1.9,3.0),.05,rn.uniform(CUT_-.3,DUR+.4)) for _ in range(75)]+[(rn.uniform(-7,7),rn.uniform(3.2,12),1.75,rn.uniform(CUT_-.2,DUR+.5)) for _ in range(70)],.115,5.4,30,.5,.95)
    def frame(t):
        e=t/DUR
        if t<CUT_:
            q=t/CUT_;H_.at(t,(.10*S5(t*1.1),0,6.15+.10*S5(t*1.7)),-.62+.10*S5(t*.8),pit=.05,sp=9.5);bpy.context.view_layer.update();M=H_.g.matrix_world.copy()
            for i,(o,b) in enumerate(zip(P_,((0,-.43,.035),(-.055,-.03,-.185),(.055,-.03,-.185)))):
                d=t-(1.05+.13*i);o.location=b if d<0 else M.inverted()@(M@Vector(b)+Vector((-.25*d,.5*d,-1.0*d-3.2*d*d)))
            for b,l in zip(V,VA): b.at(t,(l[0]+.2*S5(t+l[1]),l[1]+.35*t,l[2]+.25*S5(t*1.5+l[0])),3.1416 if l[1]>4 else 2.6,pit=.05)
            for i,a in enumerate(F): a.at(t,(FS[i][0],FS[i][1],0),0)
            R_.at(t);RN.at(-9);[b.at(t) for b in BN];camera((-.75+.10*q,-2.15,6.45),(.05,.6,5.95-.16*sm(1.0,2.0,t)),38,5,(0,0,6.1))
        else:
            q=(t-CUT_)/(DUR-CUT_);H_.at(t,(0,0,-90))
            for b,l in zip(V,VP): b.at(t,(l[0]+.3*S5(t*.9+l[1]),l[1]+2.4-1.1*(t-CUT_),l[2]+.22*S5(t*1.5+l[0])),.0+.15*S5(l[0]),pit=.06)
            for i,a in enumerate(F):
                k=sm(CUT_+.15+.16*i,CUT_+.75+.16*i,t);up=lambda s_:pose('rest',s_)*(1-k)+(pose('raise',s_)+np.array([0,0,.02,-.10,0,.10]+[0]*6))*k;a.at(t,(FS[i][0]+.05*S5(t*5+i)*k,FS[i][1],0),(-.25,.2,0,-.2,.3)[i]+.25*S5(t*2+i)*k,R=up(-1),L=up(1),pit=-.20*k*(1-sm(CUT_+1.1,CUT_+1.7,t))+.16*sm(CUT_+1.2,CUT_+1.9,t),lean=.12*sm(CUT_+1.0,CUT_+1.8,t),smile=-.5,big=1.1,yaw=.3*S5(t*1.6+i)*k)
            R_.at(t,cover=lambda p:sm(CUT_+.1+.9*p,CUT_+.6+.9*p,t));RN.at(t);[b.at(t,1.2) for b in BN];camera((-.7+.5*q,-6.9+.35*q,1.75),(.1,2.2,2.45-.15*q),31,8,(0,.6,1.4))
elif SH in(116,122):
    calm=SH==122;sandy(11,sun=(-8,-2,4.2),e=3.6,elev=5,sc=(1,.64,.38),amb=.34);rk=smat('#a98660',.95);rocks(30,(-8,8,-3,9),rk,(.05,.25),avoid=lambda x,y,s:abs(x)<2 and y<1);st=smat('#b5653a',.85,9,.8,.02,.3);rn=random.Random(5);rocks(60,(-4.5,4.5,-2.6,6),st,(.03,.065),seed=9)
    BN=[Banner((0,0,0),c,3.2,1.2,ph=i) for i,c in enumerate(('#8c2f28','#c98a2e','#8c2f28'))];lay=((-1.9,.9,.5,1.47),(2.0,1.7,2.3,1.47),(.6,4.6,1.3,1.47));soldier(9,(0,0,-60)).at(0,(0,0,-60))
    def hel(x,y,rz,tl):
        g=empty((x,y,.10));g.rotation_euler=(tl,0,rz);H=HRX*1.13;v,f=iso(lambda P:smax(smax(ell(P,(0,0,0),H),-ell(P,(0,0,0),HRX*1.04),.01),.02-P[...,2],.02),(-.4,-.4,-.1),(.4,.4,.4),80);poly('h',v,f,_steel,par=g);cyl((0,0,H[2]*.95),(0,0,H[2]+.13),.035,_steel,.004,par=g);return g
    hel(-.75,-.35,.6,.35);hel(1.35,.25,2.,1.9);hel(-2.6,2.6,1.,1.2)
    for x,y,a in((.3,.35,.4),(-1.2,1.6,1.1),(2.5,.6,-.5),(1.2,2.9,.2)): dx,dy=math.cos(a)*.95,math.sin(a)*.95;cyl((x-dx,y-dy,.05),(x+dx,y+dy,.06),.017,plain('#6b4527',.7));cyl((x+dx,y+dy,.06),(x+dx*1.24,y+dy*1.24,.06),.045,_steel,.003)
    DU=Dust(34,'#dcb78c');Q=[(rn.uniform(-5,5),rn.uniform(-.5,9),rn.uniform(0,1),rn.uniform(1.4,3.0)) for _ in range(34)]
    if not calm: rr=random.Random(4);RN=Rain([(rr.uniform(-3.6,3.8),rr.uniform(-1.2,6),.05,rr.uniform(-.5,DUR-.8)) for _ in range(70)],.10,6.5,18,.4,.6);B0=Bird(1.);stones(B0,.05);V=[B0]+[Bird(rr.uniform(.85,1.15),B0) for _ in range(12)];VQ=[(rr.uniform(-6,6),rr.uniform(3,12),rr.uniform(4.6,6.6)) for _ in V]
    if not calm: F=[soldier(i,spear=False) for i in range(5)];FP=[rpath((x,y),(vx,1.45)) for x,y,vx in((-1.5,.6,-.35),(.3,1.8,.1),(1.9,.4,.4),(-3.0,2.6,-.5),(3.2,2.8,.5))];el=Elephant();EP=(2.9,5.4)
    def frame(t):
        e=t/DUR
        for i,(b,(x,y,rz,tl)) in enumerate(zip(BN,lay)):
            k=1. if calm else sm(.2+.35*i,1.3+.35*i,t);b.g.location=(x,y,.06*k);b.g.rotation_euler=(tl*k*1.05,0,rz);b.at(t*(.25 if calm else 1),.25+.75*(1-k))
        if not calm:
            for a,p in zip(F,FP): go(a,p,t,run=1.,smile=-.5)
            RN.at(t)
            for b,l in zip(V,VQ): b.at(t,(l[0]+.4*S5(t+l[1]),l[1]+.5*t,l[2]+.25*S5(t*1.4+l[0])),2.9,pit=.05)
            w=(1.01*t/1.35,1.35,1.);el.at(t,(EP[0]+.35*t,EP[1]+.95*t,0),2.85,walk=w,curl=.6);elog(el,t,w)
        for i,(x,y,p,r_) in enumerate(Q): q=(t*(.10 if calm else .24)+p)%1;DU.put(i,(x+(.8 if calm else 1.4)*q,y+(0 if calm else 1.5*q),.35+(.4 if calm else 1.7)*q),r_*(.7+.7*q)*(1.1 if calm else 1),(.10 if calm else .33)*math.sin(q*3.1416))
        camera((-.6+.5*e,-4.4+.8*e,.85+.2*e) if calm else (-.3+.4*e,-6.0+.4*e,1.6),(0,1.6,.45) if calm else (.1,4,1.35),34,6,(-.5,0,.3) if calm else (0,2,1))
elif SH==117:
    sandy(6,col='#b98f57',sun=(-8,2,3.4),e=4.2,elev=5,sc=(1,.62,.34),amb=.34);Lt('AREA',(4,-6,4),(0,1,.5),160,(1,.84,.66),4);sw=[plain(c,.75,30,.3) for c in('#d9b25c','#c99a48','#e6c678')];rn=random.Random(2);base=[]
    for k in range(6):
        h=rn.uniform(.22,.5);b=rn.uniform(-.22,.22);o=tube('stw',[(0,0,0),(b*.3,0,h*.5),(b,rn.uniform(-.1,.1),h)],[.011,.009,.006],sw[k%3],None,0,0,na=7,n=10);o.location=(0,0,-60);base.append(o)
    ST=[inst(base[rn.randrange(6)],(rn.uniform(-7,7),y,0),rn.uniform(0,6.3),rn.uniform(.7,1.3)) for y in [(-2.6+11*rn.random()**1.4) for _ in range(1700)]];FL=[]
    for k in range(150): o=inst(base[rn.randrange(6)],(0,0,0),0,rn.uniform(.5,.95));FL.append((o,rn.uniform(-7,7),rn.uniform(-2.6,6),rn.uniform(.1,2.2),rn.uniform(1.6,3.4),rn.uniform(0,6.3)))
    DU=Dust(10,'#e0c08a')
    def frame(t):
        e=t/DUR
        for i,o in enumerate(ST[::2]): o.rotation_euler[1]=.16+.13*S5(t*3.1-o.location.x*.9+i*.01)
        for o,x,y,z,v,p in FL: q=((x+7+v*t)%14)-7;o.location=(q,y,z*(1+.25*S5(t*1.7+p))+.05);o.rotation_euler=(t*2.4+p,t*3.1+p*2,p+t)
        for i in range(10): q=((i*1.6+1.3*t)%16)-8;DU.put(i,(q,1+(i%5)*1.4,.5),2.0,.16)
        camera((-.8+1.0*e,-3.9,.62+.18*e),(0,2,.72),35,5,(0,-.6,.4))
elif SH==123:
    sandy(6,sun=(-6,-5,5),e=3.4,amb=.38);H_=Bird(1.);rk=smat('#a07a5a',.95,1.6,.8,.12,.28);v,f=iso(lambda P:ell(P,(0,0,0),(.62,.5,.42))+.10*noise3(P,.7,5,3),(-1.,-1.,-.8),(1.,1.,.8),70);poly('perch',v,f,rk).location=(0,0,.22);rocks(18,(-4,4,-.6,5),rk,(.06,.3),avoid=lambda x,y,s:abs(x)<1.1);st=smat('#b5653a',.85,9,.8,.02,.3);bpy.context.view_layer.update();top=bpy.data.objects['perch'].ray_cast(Vector((0,.05,3)),Vector((0,0,-1)))[1].z+.22
    v,f=iso(lambda P:np.linalg.norm(P*[1,1.1,1.2],axis=-1)-.8+.25*noise3(P,1.1,41,2),(-1.2,)*3,(1.2,)*3,24);pb=poly('peb',v,f,st);pb.scale=(.045,)*3;yv=-.36;hz=bpy.data.objects['perch'].ray_cast(Vector((.10,yv+.1,3)),Vector((0,0,-1)))[1].z+.22;pb.location=(.10,yv+.1,hz+.03)
    for q in(-1,1): cyl((q*.045,.02,-.09),(q*.045,.0,-.17),.011,plain('#e39a3c',.45),par=H_.g)
    T=tree(smat('#5f8038',.7,4,.2,.02,.3),smat('#6b4a30'),4,3200);T.location=(3.2,6,0);clone(T,(-4,8,0),1,1.2);flowers(26,(-2.5,2.5,-.4,3),('#e58fa6','#f3d06a'),avoid=lambda x,y,s=0:abs(x)<.75)
    def frame(t):
        # lands, looks around, a small hop, opens its wings at the end
        e=t/DUR;k=sm(0,1.1,t);o=ges(t,3.7,4.7,.3,.4);hop=.07*max(0,S5((t-2.4)*9)) if 2.4<t<2.75 else 0;fo=k*(1-o);H_.at(t,(-1.7*(1-k)-.04,.05+.5*(1-k),top+.17+.7*(1-k)+hop),.35*S5(t*1.6)*k+1.1*(1-k)*-1,pit=.10*S5(t*2.3)*k-.08,fl=max(1-k,.7*o),fold=fo,sp=11);camera((.35-.35*e,-2.15+.25*e,.92),(-.02,0,top+.16),50,4,(0,-.15,top+.2))
r=S.render;r.engine='CYCLES';cy=S.cycles;cy.device='CPU';cy.samples=int(os.environ.get('SPP',4));cy.use_adaptive_sampling=True;cy.adaptive_threshold=.05;cy.max_bounces=4;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.denoising_prefilter='FAST';cy.seed=3
r.resolution_x=int(os.environ.get('W',960));r.resolution_y=r.resolution_x*9//16;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.08;r.image_settings.file_format='PNG';r.use_persistent_data=True;r.threads_mode='FIXED';r.threads=int(os.environ.get('TH',2))
FPS=float(os.environ.get('FPS',12));D_='e%02d'%SH
finish(SH);cy.use_light_tree=False;cy.max_bounces=3;cy.diffuse_bounces=2;cy.glossy_bounces=1;cy.transmission_bounces=1;cy.transparent_max_bounces=(24 if SH in(107,111,112,115,116,117,121,122) else 4)
if A[1]=='steps':
    import pickle;LOGGING[0]=True;C_=[];ids={}
    for q in range(int(DUR*50)):
        i0=len(LOG);frame(q/50);C_.append((q/50,tuple(co.location),tuple(co.matrix_world.to_3x3().col[0])))
    pickle.dump(([(t,ids.setdefault(k,len(ids)),*r_) for t,k,*r_ in LOG],C_),open(f'ep2w/steps_{SH:02d}.pkl','wb'));json.dump(ELS,open(f'ep2w/els_{SH}.json','w'));print('logged',len(LOG));sys.exit()
if A[1]=='still': lst=[(f'se_{SH:02d}_{i}.png',float(t)) for i,t in enumerate(A[2:])]
else: os.makedirs(D_,exist_ok=True);n=int(round(DUR*FPS))+1;CUT=json.load(open('cut.json')).get(str(SH),[0,DUR]) if False else [0,DUR];lst=[(f'{D_}/{i:04d}.png',i/FPS) for i in range(int(A[2]),n,int(A[3])) if CUT[0]-1.01/FPS<=i/FPS<=CUT[1]+1.01/FPS]
_c0=camera;_fr=[None]
FRAME=''
for fn,t in lst:
    if A[1]!='still' and os.path.exists(fn): continue
    t0=time.time();frame(t);[setattr(o,'rotation_euler',co.rotation_euler) for d_ in DUSTS for o in d_.o];_fr[0]=_fr[0] or (FRAME and frame_leaves(FRAME));r.filepath=os.path.abspath(fn)[:-4]+'_t.png';bpy.ops.render.render(write_still=True);os.replace(r.filepath,fn);print('F',fn,round(time.time()-t0,1),flush=True)
print('part done')
