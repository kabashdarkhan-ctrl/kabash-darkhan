# set pieces for episode 3: camels and cows, the well, rooms, the hall of columns, the prison, silos, wheat, palms, stars. exec'd before the shots
def polar(r0,mat,H=lambda x,y:0*x,R=9000,nr=170,na=220,c=(0,0),name='polar'):
    r=np.geomspace(r0,R,nr);a=np.linspace(0,6.283185,na,endpoint=False);A_,R_=np.meshgrid(a,r);x,y=c[0]+R_*np.cos(A_),c[1]+R_*np.sin(A_);z=np.where(R_<70,H(x,y),-.02);ix=np.arange(nr*na).reshape(nr,na);n=np.roll(ix,-1,1)
    return poly(name,np.column_stack([x.ravel(),y.ravel(),z.ravel()]),np.stack([ix[:-1],n[:-1],n[1:],ix[1:]],-1).reshape(-1,4),mat)
def deep(o,par,mp):
    n=o.copy();BC.objects.link(n);n.parent=par;mp[o.name]=n
    for c in o.children: deep(c,n,mp)
    return n
def emat(col,e=1.,a=1.,tex=False):
    m,t,b=nt('emat');em=N(t,'ShaderNodeEmission');em.inputs[0].default_value=[*col,1] if not isinstance(col,str) else lin(col)+[1];em.inputs[1].default_value=e;o=next(x for x in t.nodes if x.type=='OUTPUT_MATERIAL')
    if a<1: tr=N(t,'ShaderNodeBsdfTransparent');mx=N(t,'ShaderNodeMixShader');mx.inputs[0].default_value=a;t.links.new(tr.outputs[0],mx.inputs[1]);t.links.new(em.outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],o.inputs[0]);m['a']=mx.name
    else: t.links.new(em.outputs[0],o.inputs[0])
    m['e']=em.name;return m
def sete(m,e=None,a=None):
    if e is not None: m.node_tree.nodes[m['e']].inputs[1].default_value=e
    if a is not None: m.node_tree.nodes[m['a']].inputs[0].default_value=a
def fadeable(o):
    # opacity of every part follows the object colour's alpha
    for c in [o]+list(o.children_recursive):
        if c.type!='MESH': continue
        for m in c.data.materials:
            if m is None or m.get('fd'): continue
            t=m.node_tree;u=next(x for x in t.nodes if x.type=='OUTPUT_MATERIAL');s=u.inputs[0].links[0].from_socket;oi=N(t,'ShaderNodeObjectInfo');tr=N(t,'ShaderNodeBsdfTransparent');mx=N(t,'ShaderNodeMixShader');t.links.new(oi.outputs['Alpha'],mx.inputs[0]);t.links.new(tr.outputs[0],mx.inputs[1]);t.links.new(s,mx.inputs[2]);t.links.new(mx.outputs[0],u.inputs[0]);m['fd']=1
def fade(o,a):
    for c in [o]+list(o.children_recursive):
        if c.type=='MESH': c.color=(1,1,1,a);c.hide_render=a<.01
class Quad:
    # an original camel or cow with glowing eyes; every foot stands still on the ground while it carries weight
    def __init__(s,kind='camel',sc=1.,col=None,fat=1.,load=1,src=None,rug='#a5342c'):
        s.kind=kind;s.sc=sc;s.ph=random.random()*6.3;cm=kind=='camel'
        if src is not None:
            mp={};s.g=deep(src.g,None,mp);f=lambda o:mp[o.name];s.b=f(src.b);s.n=f(src.n);s.h=f(src.h);s.tl=f(src.tl);s.legs=[(f(l),f(l2),x,y) for l,l2,x,y in src.legs];s.e=[f(o) for o in src.e];s.H=src.H;return
        s.g=empty();s.b=empty((0,0,0),s.g);m=matte(col or ('#c99a62' if cm else '#a9683c'),.85,.10,.25);dk=plain('#4a3426',.7,20,.2)
        if cm:
            s.H=1.32;body=lambda P:smin(smin(ell(P,(0,.02,1.56),(.37,.84,.38)),ell(P,(0,-.50,1.55),(.30,.40,.36)),.18),ell(P,(0,.10,1.98),(.21,.34,.30)),.26)
        else:
            s.H=.80;q=fat;lean=max(0,1-fat)
            def body(P):
                d=smin(ell(P,(0,.05,1.02),(.42*q,.80,.44*q)),ell(P,(0,-.48,1.05),(.33*q,.36,.40*q)),.16);d=smin(d,ell(P,(0,.62,1.10),(.30*q,.26,.32*q)),.12)
                if lean: d=d+.022*np.cos(P[...,1]*26)*np.clip(1-np.abs(P[...,1]-.05)/.55,0,1)*np.clip(np.abs(P[...,0])*6,0,1);d=smin(d,cap(P,(0,-.55,1.05+.36*q),(0,.72,1.05+.36*q),.045,.045),.06);d=smin(d,ell(P,(.17,.60,1.24),(.08,.11,.07)),.05);d=smin(d,ell(P,(-.17,.60,1.24),(.08,.11,.07)),.05)
                return d
        v,f=iso(body,(-.8,-1.2,.3),(.8,1.2,2.6),110);poly('qbody',v,f,m,par=s.b)
        if not cm and fat>.9:
            wm=matte('#f1e4d0',.85,.1,.25);v,f=iso(lambda P:smax(body(P)-.006,ell(P,(0,.10,.74),(.55,.62,.30))+.05*noise3(P,.5,3,2),.03),(-.8,-1.2,.3),(.8,1.2,2.6),100);poly('qbelly',v,f,wm,par=s.b)
        H=s.H;a_,b_=.52*H,.48*H;r0,r1,r2=(.125,.075,.058) if cm else (.125*(.6+.4*fat),.080*(.75+.25*fat),.062);s.legs=[];W=(.20,.22) if cm else (.21*(.55+.45*fat),)*2
        for i,(x,y) in enumerate(((-W[0],-.55),(W[0],-.55),(-W[1],.56),(W[1],.56))):
            l=empty((x,y,H),s.g);v,f=iso(lambda P:smin(cap(P,(0,0,.10),(0,0,-a_),r0,r1),ell(P,(0,0,-a_),(r1*1.15,)*3),.03),(-.3,-.3,-a_-.2),(.3,.3,.4),50);poly('qleg',v,f,m,par=l);l2=empty((0,0,-a_),l)
            v,f=iso(lambda P:smin(cap(P,(0,0,0),(0,0,-b_+.07),r1*.95,r2),ell(P,(0,-.03,-b_+.045),(.095,.115,.05) if cm else (.072,.085,.055)),.04),(-.2,-.25,-b_-.05),(.2,.2,.2),50);poly('qleg2',v,f,m,par=l2);s.legs.append((l,l2,x,y))
            if not cm: ball((0,-.03,-b_+.035),.078,dk,(1,1.15,.52),l2)
        s.n=empty((0,-.72,1.60) if cm else (0,-.72,1.16),s.g);ge=glow();s.e=[]
        if cm:
            v,f=iso(lambda P:smin(smin(cap(P,(0,.12,.02),(0,-.30,-.12),.23,.165),cap(P,(0,-.30,-.12),(0,-.56,.14),.165,.130),.10),cap(P,(0,-.56,.14),(0,-.60,.60),.130,.105),.10),(-.35,-.9,-.5),(.35,.4,.9),80);poly('qneck',v,f,m,par=s.n);s.h=empty((0,-.60,.60),s.n)
            hd=lambda P:smin(smin(ell(P,(0,-.05,.04),(.150,.200,.150)),ell(P,(0,-.27,-.025),(.110,.170,.095)),.10),ell(P,(0,-.02,.16),(.09,.10,.07)),.05);v,f=iso(hd,(-.3,-.6,-.3),(.3,.3,.4),80);poly('qhead',v,f,m,par=s.h)
            for q in(-1,1): v,f=iso(lambda P:ell(P,(0,0,.06),(.035,.025,.075)),(-.1,-.1,-.05),(.1,.1,.2),30);o=poly('qear',v,f,m,par=s.h);o.location=(q*.115,.05,.12);o.rotation_euler=(-.2,q*.5,0);s.e.append(ball((q*.128,-.135,.075),.044,ge,(.55,.9,1.2),s.h));ball((q*.045,-.425,-.01),.012,dk,(1,.6,1),s.h)
            tube('qm',[(-.055,-.425,-.065),(0,-.445,-.06),(.055,-.425,-.065)],[.006,.006],dk,s.h,0,0,na=8,n=14)
        else:
            v,f=iso(lambda P:cap(P,(0,.18,-.06),(0,-.20,.10),.25*(.5+.5*fat),.165*(.75+.25*fat)),(-.4,-.6,-.5),(.4,.6,.5),60);poly('qneck',v,f,m,par=s.n);s.h=empty((0,-.24,.14),s.n);k=.82+.18*fat
            hd=lambda P:smin(ell(P,(0,-.05,.02),(.180*k,.195,.185)),ell(P,(0,-.24,-.08),(.130*k,.165,.120)),.10);v,f=iso(hd,(-.4,-.6,-.4),(.4,.4,.4),80);poly('qhead',v,f,m,par=s.h);ball((0,-.36,-.105),.105,plain('#d9a593',.6,20,.1),(1.15*k,.62,.82),s.h,4)
            for q in(-1,1):
                ball((q*.05,-.425,-.09),.014,dk,(1,.6,1),s.h);v,f=iso(lambda P:ell(P,(q*.13,0,0),(.13,.035,.065)),(-.3,-.1,-.1),(.3,.1,.1),36);o=poly('qear',v,f,m,par=s.h);o.location=(q*.13,.03,.09);o.rotation_euler=(0,q*.25,0)
                tube('qhorn',[(q*.09,.02,.17),(q*.19,.0,.25),(q*.22,-.04,.36),(q*.17,-.06,.44)],[.036,.031,.022,.008],plain('#ead9ba',.4,20,.1),s.h,0,0,na=16,n=24);s.e.append(ball((q*.112*k,-.185,.06),.046,ge,(.75,.6,1.2),s.h))
        s.tl=empty((0,.84 if cm else .86,1.62 if cm else 1.18),s.g);L_=.55 if cm else .72;tube('qtail',[(0,-.05,0),(0,.07,-.12),(0,.07,-L_*.6),(0,.05,-L_)],[.032,.026,.020,.016],m,s.tl,0,0,na=12,n=20);ball((0,.05,-L_-.06),.045,dk,(.8,.8,1.7),s.tl)
        if cm and load:
            r_=plain(rug,.85,30,.3);gd=plain('#d9a441',.5,20,.2)
            for y,z,o_,mm in(((-.42,.55),1.42,.045,r_),((-.47,-.40),1.42,.06,gd),((.53,.60),1.42,.06,gd)): v,f=iso(lambda P:smax(smax(smax(np.abs(body(P)-.03)-o_,y[0]-P[...,1],.02),P[...,1]-y[1],.02),z-P[...,2],.02),(-.7,-.7,1.2),(.7,.8,2.5),100);poly('qrug',v,f,mm,par=s.b)
            sk=cloth('#b98f5c',1.2);full=load==1
            for q in(-1,1):
                fn=(lambda P:smin(ell(P,(0,0,0),(.21,.36,.30)),ell(P,(0,0,.27),(.08,.16,.10)),.10)+.035*noise3(P,.32,4,2)) if full else (lambda P:ell(P,(0,0,-.02),(.075,.30,.33))+.05*noise3(P,.24,4,2));v,f=iso(fn,(-.4,-.6,-.6),(.4,.6,.6),60);o=poly('qsack',v,f,sk,par=s.b);o.location=(q*(.53 if full else .42),.06,1.50 if full else 1.48);tube('qrope',[(q*(.50 if full else .43),.06,1.80),(q*.25,.06,2.06),(0,.06,2.30)],[.016,.016],plain('#6b4527'),s.b,0,0,na=8,n=16)
    def at(s,t,loc,rz=0,walk=None,yaw=0.,pit=0.,neck=0.,roll=0.):
        ph,st,wk=walk or (0.,1.,0.);sw=math.sin(TAU*ph)*wk;c2=math.cos(2*TAU*ph)*wk;cm=s.kind=='camel';idle=(1-wk)*math.sin(t*.5+s.ph);H=s.H
        s.g.location=(loc[0],loc[1],loc[2]+.012*c2*s.sc);s.g.rotation_euler=(0,roll,rz);s.g.scale=(s.sc,)*3
        for i,(l,l2,x,y) in enumerate(s.legs):
            a=b=0.
            if wk:
                q=(ph-((.12,.62,0.,.5) if cm else (.25,.75,0.,.5))[i])%1;A_=min(.42*H,.33*st/s.sc)
                if q<.66: f=-A_+2*A_*q/.66;k=0.
                else: u=(q-.66)/.34;f=A_-2*A_*u*u*(3-2*u);k=math.sin(u*3.1416)**1.3*min(1.,.4+st/1.5)
                a=(math.asin(max(-.9,min(.9,f/H)))-(.50 if i<2 else .40)*k)*wk;b=(.98 if i<2 else .78)*k*wk
            l.rotation_euler=(a,0,0);l2.rotation_euler=(b,0,0)
        s.b.location=(.018*sw+.012*idle,0,.010*c2);s.b.rotation_euler=(.008*c2,.022*sw+.010*idle,.015*math.cos(TAU*ph)*wk);s.b.scale=(1,1,1+.008*math.sin(t*1.6+s.ph))
        s.n.rotation_euler=(neck+.045*math.cos(2*TAU*ph+.6)*wk+.025*math.sin(t*.8+s.ph)*(1-wk),0,.55*yaw+.03*sw);s.h.rotation_euler=(pit-neck*.55-.035*math.cos(2*TAU*ph+.2)*wk+.03*math.sin(t*1.1+s.ph),.02*math.sin(t*.7+s.ph),.45*yaw)
        s.tl.rotation_euler=(.06*math.sin(t*.9),0,.22*math.sin(t*1.7+s.ph)+.18*sw);bl=1-max(0,1-abs(((t+s.ph)%3.9)-.1)/.1)
        for e in s.e: e.scale=(e.scale[0],e.scale[1],1.2*max(bl,.08))
def qgo(q,P,t,z=0,**k): (x,y),h,w=P(t);q.at(t,(x,y,z),h,walk=w,**k)
def qpath(p,v,st=1.35): return Path(lambda t:(p[0]+v[0]*t,p[1]+v[1]*t),DUR+1,stride=st)
STM=[None]
def stmats():
    if STM[0] is None: STM[0]=[smat(c,.95,2.2,.7,.04,.22) for c in('#a68a68','#b79a74','#957a5b','#c0a47e')]
    return STM[0]
def ring(z,r,n,h,d=.26,seed=1,par=None,gap=.025):
    # one course of stones laid in a circle
    ms=stmats();rr=random.Random(seed*31+int(z*100));w=6.2832*(r+d*.5)/n-gap
    if (n,h,d) not in RB: RB[(n,h,d)]=[boxm((0,0,-90),(w*rr.uniform(.97,1.),d,h-gap),m,.045) for m in ms]
    for i in range(n): a=(i+.5*(int(round(z/h))%2)+rr.uniform(-.04,.04))/n*6.2832;o=RB[(n,h,d)][rr.randrange(4)].copy();BC.objects.link(o);o.parent=par;q=r+d*.5+rr.uniform(-.018,.018);o.location=(q*math.cos(a),q*math.sin(a),z+h/2);o.rotation_euler=(0,0,a+1.5708)
RB={}
def well(loc=(0,0,0),deep_=6.,frame=True,water=True):
    g=empty(loc);[ring(z,.80,13,.24,par=g,seed=3) for z in(0,.24,.48)]
    if deep_: [ring(-.24*k,.80,13,.24,par=g,seed=3+k%3) for k in range(1,int(deep_/.24))]
    if water: o=cyl((0,0,-deep_-.1),(0,0,-deep_+.02),1.0,plain('#16455c',.06,3,.1),par=g)
    if frame:
        wd=plain('#6b4527',.75,10,.5)
        for q in(-1,1): cyl((q*1.20,0,-.1),(q*1.16,0,2.15),.065,wd,.055,par=g);cyl((q*1.18,.34,-.1),(q*1.16,0,1.35),.045,wd,.04,par=g)
        cyl((-1.38,0,2.12),(1.38,0,2.12),.052,wd,par=g);o=cyl((-.07,0,2.12),(.07,0,2.12),.17,plain('#7a4f2c',.6,10,.5),par=g)
    return g
ROPE=lambda:plain('#c9a56a',.85,60,.6)
def rope(pts,r=.016,par=None): return tube('rope',pts,[r,r],ROPE(),par,0,0,na=10,n=max(20,len(pts)*8))
class RopeLine:
    # a rope rebuilt every frame through the given points
    def __init__(s,n=24,r=.016,k=8): s.n,s.k,s.r=n,k,r;ix=np.arange(n*k).reshape(n,k);s.o=poly('rope',np.zeros((n*k,3)),np.array([(ix[i,j],ix[i,(j+1)%k],ix[i+1,(j+1)%k],ix[i+1,j]) for i in range(n-1) for j in range(k)]),ROPE())
    def put(s,P):
        P=np.array(P,float);d=np.insert(np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1)),0,0);u=np.linspace(0,d[-1],s.n);C=np.stack([np.interp(u,d,P[:,j]) for j in range(3)],1);T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-9;A_=np.cross(T,np.array([.31,.95,.05]));A_/=np.linalg.norm(A_,axis=1)[:,None]+1e-9;B_=np.cross(T,A_);a=np.linspace(0,6.283,s.k,endpoint=False)
        V=C[:,None]+s.r*(np.cos(a)[None,:,None]*A_[:,None]+np.sin(a)[None,:,None]*B_[:,None]);s.o.data.vertices.foreach_set('co',V.reshape(-1).astype('f4'));s.o.data.update();s.o.data.shade_smooth()
def sag(a,b,s=.25,n=9): a,b=np.array(a,float),np.array(b,float);return [tuple(a+(b-a)*u-np.array([0,0,4*s*u*(1-u)])) for u in np.linspace(0,1,n)]
def bucket(par=None):
    g=empty((0,0,0),par);o=lathe('bk',[(0,.13,1),(.02,.15,1),(.30,.19,1),(.32,.19,1)],plain('#7a4f2c',.7,10,.6),na=48,nz=30,yr=1,thick=.018,par=g)
    for z in(.07,.24): lathe('bh',[(z,.165+.1*z,1),(z+.035,.170+.1*z,1)],plain('#8b7a5a',.5),na=48,nz=6,yr=1,thick=.008,par=g)
    tube('bhd',[(-.185,0,.30),(-.12,0,.48),(0,0,.55),(.12,0,.48),(.185,0,.30)],[.012,.012],ROPE(),g,0,0,na=8,n=30);return g
def wallhole(y,x0,x1,h,hole,mat,th=.35,par=None):
    # a plastered wall with one opening (xa,xb,za,zb)
    a,b,c,d=hole;L_=[((x0+a)/2,a-x0,h/2,h),((b+x1)/2,x1-b,h/2,h),((a+b)/2,b-a,(d+h)/2,h-d)]+([((a+b)/2,b-a,c/2,c)] if c>.01 else [])
    for x,w,z,hh in L_:
        o=boxm((x,y,z),(w+.002,th,hh),mat,.004)
        if par: o.parent=par
class Curtain:
    def __init__(s,x0,x1,y,z0,z1,col='#c98a5a',ph=0.): s.a=(x0,x1,y,z0,z1);s.ph=ph;n,m=44,30;s.u,s.v=np.meshgrid(np.linspace(0,1,n),np.linspace(0,1,m),indexing='ij');ix=np.arange(n*m).reshape(n,m);s.o=poly('cur',np.zeros((n*m,3)),np.stack([ix[:-1,:-1],ix[1:,:-1],ix[1:,1:],ix[:-1,1:]],-1).reshape(-1,4),cloth(col,1.6));q=s.o.modifiers.new('t','SOLIDIFY');q.thickness=.010
    def at(s,t,wind=1.):
        x0,x1,y,z0,z1=s.a;u,v=s.u,s.v;w=(1-v)**1.4*wind;x=x0+(x1-x0)*(u*(1-.10*w)+.02*np.sin(t*1.1+s.ph)*w);Y=y+.035*np.sin(u*31)+w*(-.16-.13*np.sin(t*1.5+s.ph+u*2.)-.05*np.sin(t*3.1+u*5));z=z0+(z1-z0)*v+.06*w*(.5+.5*np.sin(t*1.5+s.ph));s.o.data.vertices.foreach_set('co',np.stack([x,Y,z],-1).reshape(-1).astype('f4'));s.o.data.update();s.o.data.shade_smooth()
def lamp(loc,k=30.,par=None):
    # small clay oil lamp with a living flame
    g=empty(loc);cl=plain('#b0643a',.7,14,.3);v,f=iso(lambda P:smax(smin(ell(P,(0,0,.05),(.11,.11,.055)),ell(P,(0,-.12,.06),(.04,.08,.035)),.04),P[...,2]-.085,.012),(-.2,-.25,-.05),(.2,.2,.15),50);poly('lmp',v,f,cl,par=g);fl=lathe('fl',[(0,.006,1),(.03,.020,1),(.06,.016,1),(.115,.002,1)],glow((1,.55,.14),9.),par=g,na=24,nz=20,yr=1);fl.location=(0,-.17,.075);d=bpy.data.lights.new('lp','POINT');d.energy=k;d.color=(1,.56,.24);d.shadow_soft_size=.06;o=bpy.data.objects.new('lp',d);BC.objects.link(o);o.location=(loc[0],loc[1]-.20,loc[2]+.24)
    def up(t,m=1.): q=1+.10*math.sin(t*9)+.06*math.sin(t*17.3);fl.scale=(1,1,q);fl.rotation_euler=(.10*math.sin(t*5),.10*math.sin(t*6.7),0);d.energy=k*m*(1+.06*math.sin(t*8)+.04*math.sin(t*13))
    return up
def carpet(x,y,w,h,cols=('#7c2f2c','#d9b06a','#27506a'),z=.012,rz=0):
    g=empty((x,y,z));g.rotation_euler=(0,0,rz);k=0
    for i,(q,c) in enumerate(((0,cols[0]),(.10,cols[1]),(.14,cols[2]),(.42,cols[1]),(.46,cols[0]))): o=boxm((0,0,i*.004),(w-2*q,h-2*q,.02),cloth(c,2.),.006);o.parent=g
    return g
def sackfull(loc,sc=1.,rz=0,seed=1,open_=False):
    # tied sack; with open_ a rolled rim and grain heaped inside
    k=('so' if open_ else 'sf')
    if k not in RB:
        m=cloth('#c4a06c',1.3)
        if open_:
            o=lathe('sack',[(0,.20,1),(.04,.27,1),(.25,.315,1),(.48,.285,1),(.60,.272,1)],m,fold=lambda t,a,z:.014*np.sin(9*a+z*5)+.010*np.sin(17*a),na=120,nz=70,yr=.95,thick=.012);ri=tube('rim',[(.292*math.cos(a),.278*math.sin(a),.598+.008*math.sin(a*5)) for a in np.linspace(0,6.2832,34)],[.036,.036],m,o,.05,1,na=16,n=120);o2=heap(.265,.10);o2.parent=o;o2.location=(0,0,.535)
        else: v,f=iso(lambda P:smin(smin(ell(P,(0,0,.30),(.29,.26,.31)),ell(P,(0,0,.62),(.075,.07,.10)),.10),ell(P,(0,0,.74),(.13,.11,.05)),.05)+.022*np.sin(np.arctan2(P[...,1],P[...,0])*11)*np.clip((P[...,2]-.38)*4,0,1),(-.45,-.45,-.05),(.45,.45,.95),70);v[:,2]=np.maximum(v[:,2],.0);o=poly('sack',v,f,m);lathe('tie',[(.60,.092,1),(.635,.092,1)],ROPE(),na=30,nz=5,yr=1,thick=.012,par=o)
        o.location=(0,0,-90);RB[k]=o
    n=deep(RB[k],None,{});n.location=loc;n.rotation_euler=(0,0,rz);n.scale=(sc,)*3;return n
GR=[None]
def grainmat():
    if GR[0] is None: GR[0]=smat('#e2ab4a',.55,60,.3,.004,.35)
    return GR[0]
def grain1():
    if 'gr' not in RB: o=ball((0,0,-90),.0105,grainmat(),(.62,.62,1.25),None,1);RB['gr']=o
    return RB['gr']
def heap(r,h,n=330,seed=2):
    a=np.linspace(0,1,14);X,Y=np.meshgrid(np.linspace(-1,1,40),np.linspace(-1,1,40),indexing='ij');R_=np.minimum(np.hypot(X,Y),1);g=empty();rn=random.Random(seed);A_=[(0,0,h)]+[(r*q*math.cos(b),r*q*math.sin(b),h*(1-q**1.6)) for q in np.linspace(.08,1,12) for b in np.linspace(0,6.2832,40,endpoint=False)];F=[(0,1+j,1+(j+1)%40) for j in range(40)]+[(1+i*40+j,1+i*40+(j+1)%40,1+(i+1)*40+(j+1)%40,1+(i+1)*40+j) for i in range(11) for j in range(40)];poly('heap',np.array(A_),F,grainmat(),par=g)
    b=grain1()
    for _ in range(n): q=math.sqrt(rn.random())*.97;c=rn.uniform(0,6.28);o=inst(b,(r*q*math.cos(c),r*q*math.sin(c),h*(1-q**1.6)+.004),0,rn.uniform(.85,1.2),g);o.rotation_euler=(rn.uniform(0,3),rn.uniform(0,3),rn.uniform(0,3))
    return g
KW=1.5
def ear(col='#d9a640',stalk='#c99a48',h=.95,seed=1,droop=.18,awn=True):
    # one ear of wheat: stalk, two rows of plump kernels, fine awns, one leaf
    rn=np.random.default_rng(seed);V=[];F=[];th=np.linspace(0,6.2832,8,endpoint=False);u=np.linspace(0,1,16);cx=lambda q:droop*q**2.4;C=np.stack([cx(u),0*u,h*u-.10*droop*u**3],1)
    def tubev(P,r):
        i=len(V);n=len(P)
        for p,rr in zip(P,r): V.extend([(p[0]+rr*math.cos(a),p[1]+rr*math.sin(a),p[2]) for a in th])
        F.extend([(i+j*8+k,i+j*8+(k+1)%8,i+(j+1)*8+(k+1)%8,i+(j+1)*8+k) for j in range(n-1) for k in range(8)])
    tubev(C,np.interp(u,[0,1],[.0075,.0045]));K=len(F);s0=.70
    lat=np.linspace(-1.5,1.5,6)
    for i in range(22):
        q=s0+(1.03-s0)*i/21;p=np.array([cx(q),0,h*q-.10*droop*q**3]);side=(-1,1)[i%2];az=i*1.57+.4;d=np.array([math.cos(az)*.55*side,math.sin(az)*.55,.85]);d/=np.linalg.norm(d);e1=np.cross(d,[0,1,.2]);e1/=np.linalg.norm(e1);e2=np.cross(d,e1);sz=(1-.45*(i/21)**2);c=p+d*.017*(1+.6*(KW-1));j=len(V)
        for la in lat: V.extend([tuple(c+sz*(.0125*math.cos(la)*KW*(math.cos(a)*e1+math.sin(a)*e2)+.026*(1+.35*(KW-1))*math.sin(la)*d)) for a in th])
        F.extend([(j+m*8+k,j+m*8+(k+1)%8,j+(m+1)*8+(k+1)%8,j+(m+1)*8+k) for m in range(5) for k in range(8)])
        if awn: j=len(V);tp=c+d*.03+np.array([d[0]*.4,d[1]*.4,1])*rn.uniform(.08,.13)*sz;V.extend([tuple(c+.0015*e1),tuple(c-.0015*e1),tuple(tp)]);F.append((j,j+1,j+2))
    for q,l,a in((.28,.34,rn.uniform(0,6)),(.48,.28,rn.uniform(0,6))):
        j=len(V);dx,dy=math.cos(a),math.sin(a);m=9
        for k in range(m): w=k/(m-1);W=.010*(1-w)**.7;x=cx(q)+dx*l*w;y=dy*l*w;z=h*q+l*(.75*w-1.15*w*w);V.extend([(x-dy*W,y+dx*W,z),(x+dy*W,y-dx*W,z)])
        F.extend([(j+2*k,j+2*k+1,j+2*k+3,j+2*k+2) for k in range(m-1)])
    o=poly('ear',np.array(V),F,plain(col,.6,30,.2,.25,.003));o.data.materials.append(plain(stalk,.7,30,.2));mi=[1]*K+[0]*(len(F)-K);o.data.polygons.foreach_set('material_index',mi);o.location=(0,0,-90);return o
class Wheat:
    def __init__(s,n,area,bases,seed=2,sc=(.8,1.15),pw=1.,avoid=None):
        rn=random.Random(seed);s.o=[]
        while len(s.o)<n:
            x,y=rn.uniform(area[0],area[1]),area[2]+(area[3]-area[2])*rn.random()**pw
            if avoid and avoid(x,y): continue
            s.o.append((inst(bases[rn.randrange(len(bases))],(x,y,0),rn.uniform(0,6.3),rn.uniform(*sc)),rn.uniform(-.06,.06),rn.uniform(0,6.3)))
    def at(s,t,w=1.):
        for o,a,p in s.o: x,y=o.location.x,o.location.y;q=math.sin(t*1.6-x*.55-y*.25)+.35*math.sin(t*3.1+p);o.rotation_euler=(a,(.055+.055*q)*w+a,o.rotation_euler[2])
def palm(loc,h=4.2,seed=1,sc=1.):
    if 'palm' not in RB:
        g=empty((0,0,-90));tr=plain('#8a6040',.9,10,.6);R_=np.random.default_rng(3);tube('ptr',[(0,0,-.1),(.06,0,h*.35),(.18,.02,h*.72),(.30,0,h)],[.19,.145,.125,.13],tr,g,.0,1,na=24,n=60)
        for k in range(17): q=(k+.5)/17;x=.30*q**1.6;lathe('pr',[(0,.185-.055*q,1),(.05,.21-.055*q,1),(.07,.165-.05*q,1)],tr,na=24,nz=8,yr=1,par=g).location=(x,0,h*q)
        V=[];F=[]
        for i in range(17):
            a=i*2.39996;el=(.95,.45,.0)[i%3];L_=1.75;m=22;p=np.array([.30,0,h+.02]);dx,dy=math.cos(a),math.sin(a);sd=np.array([-dy,dx,0])
            for j in range(m):
                w=j/(m-1);an=el-1.75*w;d=np.array([dx*math.cos(an),dy*math.cos(an),math.sin(an)]);p=p+d*L_/m;l=.44*math.sin(3.1416*min(1,.12+w*.86))**.7+.05
                for q in(-1,1): e=sd*q*.80+d*.62+np.array([0,0,-.30]);e/=np.linalg.norm(e);b=len(V);W=d*.030;V+=[p-W,p+W,p+e*l*.6+W*.8+np.array([0,0,.02]),p+e*l,p+e*l*.6-W*.8+np.array([0,0,.02])];F.append((b,b+1,b+2,b+3,b+4))
        poly('fr',np.array(V),F,smat('#5f8a3c',.6,9,.2,.01,.3),par=g)
        dm=plain('#a5522c',.5,20,.2);[ball((.30+math.cos(q)*.20,math.sin(q)*.20,h-.14-.09*(i%3)),.05,dm,(1,1,1.3),g,2) for i,q in enumerate(np.linspace(0,6.28,22))];RB['palm']=g
    n=deep(RB['palm'],None,{});n.location=loc;n.rotation_euler=(0,0,seed*1.7);n.scale=(sc,)*3;return n
def pyramid(x,y,s,mat): h=s*.62;return poly('pyr',np.array([(x-s/2,y-s/2,0),(x+s/2,y-s/2,0),(x+s/2,y+s/2,0),(x-s/2,y+s/2,0),(x,y,h)],float),[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],mat,smooth=False)
def column(loc,h=4.2,r=.34,par=None):
    # painted column with an opening bud on top; plain colour bands, no writing
    if 'col' not in RB:
        g=empty((0,0,-90));st=smat('#dcb98a',.9,1.8,.3,.02,.15);T_=[plain(c,.7,20,.2) for c in('#2f7f86','#b5452f','#d9a441','#2f4f7a')];mk=lambda pr,m:lathe('cl',pr,m,na=64,nz=40,yr=1,par=g)
        mk([(0,r*1.5,1),(.16,r*1.5,1),(.20,r*1.25,1)],st);mk([(.18,r*.92,1),(.5,r*1.04,1),(h*.5,r*.96,1),(h*.80,r*.80,1)],st)
        for i in range(4): mk([(h*.80+i*.07,r*.84,1),(h*.80+i*.07+.035,r*.88,1),(h*.80+i*.07+.07,r*.84,1)],T_[i])
        mk([(h*.80+.28,r*.80,1),(h*.86+.20,r*1.05,1),(h*.93+.12,r*1.42,1),(h*.96+.12,r*1.46,1),(h*.965+.12,r*1.1,1)],T_[0]);k=16
        for i in range(k): a=i/k*6.2832;tube('pt',[(math.cos(a)*r*.83,math.sin(a)*r*.83,h*.80+.29),(math.cos(a)*r*1.10,math.sin(a)*r*1.10,h*.86+.20),(math.cos(a)*r*1.46,math.sin(a)*r*1.46,h*.945+.12)],[.032,.05,.02],T_[2 if i%2 else 1],g,0,0,na=8,n=16)
        for z0 in(.42,.50): mk([(z0,r*1.05,1),(z0+.05,r*1.06,1)],T_[1 if z0<.45 else 2])
        o=boxm((0,0,h+.16),(r*2.3,r*2.3,.26),st,.03);o.parent=g;RB['col']=g
    n=deep(RB['col'],None,{});n.location=loc;n.parent=par;return n
def hall(depth=5,dx=2.5,dy=2.6,h=4.2,back=True,door=True):
    # throne hall without a throne: two rows of columns, warm floor, a tall doorway at the far end
    fl=[smat(c,.35,2.,.1,.004,.12) for c in('#d2ab7c','#c59a6b')];y1=depth*dy
    for i in range(-4,5):
        for j in range(-3,depth*2+1): boxm((i*1.3,j*1.3-1,-.05),(1.29,1.29,.10),fl[(i+j)%2],.008)
    for j in range(depth):
        for q in(-1,1): column((q*dx,j*dy+.8,0),h)
    if back: boxm((0,y1+161,-.12),(400,320,.1),smat('#d8b184',.95,.5,.3,.05,.1),.01);[palm((x,y1+y,0),4.2,i,1.) for i,(x,y) in enumerate(((-1.7,11),(1.9,16),(-.3,24)))]
    wl=smat('#e0bd8e',.92,1.4,.3,.02,.14);tl=plain('#2f7f86',.7,20,.2);gd=plain('#d9a441',.5,20,.2);rd_=plain('#b5452f',.7,20,.2)
    for q in(-1,1):
        boxm((q*(dx+1.75),y1/2-1.5,h/2),(.3,y1+7,h+.6),wl,.02)
        for z,m,w in((.55,rd_,.09),(.70,gd,.05),(h-.55,tl,.14)): boxm((q*(dx+1.58),y1/2-1.5,z),(.04,y1+7,w),m,.006)
        boxm((q*dx,y1/2-1.5,h+.46),(.7,y1+7,.36),wl,.03)
    if back:
        wallhole(y1+.6,-dx-1.8,dx+1.8,h+.6,(-1.15,1.15,0,3.2),wl)
        for x,z,w,k in((-1.27,1.6,.18,3.45),(1.27,1.6,.18,3.45),(0,3.32,2.72,.22)): boxm((x,y1+.40,z),(w,.12,k),tl,.02)
    return y1
class Star:
    # a soft glowing point that faces the camera; strength travels in the object colour
    def __init__(s,loc,r=.8,col=(1,.93,.72),e=3.,m=None):
        if m is None:
            m,t,b=nt('star');tc=N(t,'ShaderNodeTexCoord');L=N(t,'ShaderNodeVectorMath',operation='LENGTH');t.links.new(tc.outputs['Object'],L.inputs[0]);sp=N(t,'ShaderNodeSeparateXYZ');t.links.new(tc.outputs['Object'],sp.inputs[0])
            M=lambda op,x,y:(lambda n:(t.links.new(x,n.inputs[0]) if hasattr(x,'node') else setattr(n.inputs[0],'default_value',x),t.links.new(y,n.inputs[1]) if hasattr(y,'node') else setattr(n.inputs[1],'default_value',y),n.outputs[0])[2])(N(t,'ShaderNodeMath',operation=op))
            ab=lambda x:M('ABSOLUTE',x,0.);d=L.outputs['Value'];fall=M('MAXIMUM',M('SUBTRACT',1.,d),0.);core=M('POWER',fall,14.);hal=M('MULTIPLY',M('POWER',fall,3.),.16)
            cr=M('DIVIDE',.0011,M('ADD',M('MULTIPLY',ab(sp.outputs[0]),ab(sp.outputs[1])),.0011));cr=M('MULTIPLY',M('MULTIPLY',cr,M('POWER',fall,3.)),.8);tot=M('ADD',M('ADD',M('MULTIPLY',core,3.),hal),cr);oi=N(t,'ShaderNodeObjectInfo');tot=M('MULTIPLY',tot,oi.outputs['Alpha']);em=N(t,'ShaderNodeEmission');em.inputs[0].default_value=[*col,1];t.links.new(M('MULTIPLY',tot,e),em.inputs[1]);tr=N(t,'ShaderNodeBsdfTransparent');ad=N(t,'ShaderNodeAddShader');t.links.new(em.outputs[0],ad.inputs[0]);t.links.new(tr.outputs[0],ad.inputs[1]);u=next(x for x in t.nodes if x.type=='OUTPUT_MATERIAL');t.links.new(ad.outputs[0],u.inputs[0])
        s.m=m;s.o=poly('star',np.array([(-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0)],float),[(0,1,2,3)],m);s.o.visible_shadow=False;s.o.visible_diffuse=False;s.loc=Vector(loc);s.r=r;DUSTS.append(Lite());DUSTS[-1].o=[s.o]
    def at(s,t,d=(0,0,0),a=1.,ph=0.): s.o.location=s.loc+Vector(d);s.o.scale=(s.r*(1+.06*math.sin(t*2.3+ph)),)*3;s.o.color=(1,1,1,a*(.88+.12*math.sin(t*3.1+ph*2)))
class Heaven:
    # eleven stars in an arc, the sun and the moon; k = how far they have bowed down
    def __init__(s,c,R=1.,sun=True):
        c=Vector(c);s.S=[];m=None
        for i in range(11):
            a=math.pi*(.06+.088*i);p=c+Vector((-math.cos(a)*13*R,0,math.sin(a)*8.2*R));q=Star(p,(1.9,1.5,1.7)[i%3]*R,m=m);m=q.m;s.S.append((q,a))
        s.sun=ball(c+Vector((-4.0*R,0,2.6*R)),1.25*R,emat((1,.62,.20),2.6),(1,1,1),None,4);s.sh=Star(c+Vector((-4.0*R,.9,2.6*R)),6.4*R,(1,.55,.20),1.5);s.moon=moonrise(tuple(c+Vector((4.0*R,0,2.6*R))),1.12*R);s.R=R;s.m0=s.moon.location.copy();s.s0=s.sun.location.copy()
        for o in(s.sun,s.moon): o.visible_shadow=False
    def at(s,t,k,a=1.):
        for i,(q,b) in enumerate(s.S): q.at(t,(math.cos(b)*1.2*k*s.R,0,-1.9*k*s.R*(.55+.45*math.sin(b))),a,i*1.3)
        s.sun.location=s.s0+Vector((.5*k*s.R,0,-1.5*k*s.R));s.sh.at(t,(.5*k*s.R,0,-1.5*k*s.R),a);s.moon.location=s.m0+Vector((-.5*k*s.R,0,-1.5*k*s.R))
def blocks(x0,x1,z0,z1,y,hole=None,h=.44,th=.36,seed=2,mats=None,par=None):
    # wall of dressed stone, with an optional opening
    ms=mats or stmats();rr=random.Random(seed);n=int(round((z1-z0)/h));H=(z1-z0)/n
    for k in range(n):
        za=z0+k*H;zb=za+H;sp=[(x0,x1)]
        if hole and zb>hole[2]+.02 and za<hole[3]-.02: sp=[(x0,hole[0]),(hole[1],x1)]
        for a,b in sp:
            x=a
            while x<b-.02:
                w=min(rr.uniform(.55,1.05),b-x);w=b-x if b-x-w<.30 else w;o=boxm((x+w/2,y+rr.uniform(-.018,.018),za+H/2),(w-.022,th,H-.022),ms[rr.randrange(len(ms))],.032);x+=w
                if par: o.parent=par
    a,b,c,d=hole or (x1,x1,z0,z1);bk=plain('#6a553f',.95)
    for p,q,u,v in((x0,a,z0,z1),(b,x1,z0,z1),(a,b,z0,c),(a,b,d,z1)):
        if q-p>.03 and v-u>.03: boxm(((p+q)/2,y+.04,(u+v)/2),(q-p,.05,v-u),bk,.002)
def silo(loc,sc=1.,rz=0,ladder=True):
    if 'silo' not in RB:
        g=empty((0,0,-90));m=smat('#d8b184',.94,1.6,.5,.04,.16);b=plain('#b5784a',.85,12,.3);lathe('sl',[(0,1.30,1),(.10,1.34,1),(1.2,1.33,1),(2.2,1.12,1),(3.0,.68,1),(3.35,.28,1),(3.42,.05,1)],m,na=72,nz=60,yr=1,par=g);lathe('sb',[(1.18,1.36,1),(1.30,1.36,1)],b,na=72,nz=6,yr=1,par=g);lathe('sc',[(3.30,.26,1),(3.36,.34,1),(3.48,.34,1),(3.56,.10,1)],b,na=40,nz=12,yr=1,par=g)
        for l,sz,mm in(((0,-1.30,.62),(.86,.20,1.05),b),((0,-1.38,.62),(.64,.12,.86),plain('#6b4527',.75,10,.5))): o=boxm(l,sz,mm,.03);o.parent=g
        RB['silo']=g
    n=deep(RB['silo'],None,{});n.location=loc;n.rotation_euler=(0,0,rz);n.scale=(sc,)*3;return n
def pdoor(loc,w=1.2,h=2.3,par=None):
    # heavy plank door on a hinge (left edge at the origin)
    g=empty(loc,par);wd=[plain(c,.75,9,.6) for c in('#6b4426','#7a4f2c','#5e3b20')];ir=plain('#4a4648',.45,20,.3);n=5
    for i in range(n): o=boxm((w*(i+.5)/n,0,h/2),(w/n-.01,.09,h-.03),wd[i%3],.012);o.parent=g
    for z in(.35,h/2,h-.35):
        o=boxm((w/2,-.055,z),(w-.06,.03,.10),ir,.008);o.parent=g
        for i in range(5): ball((w*(i+.5)/5,-.075,z),.022,ir,(1,.6,1),g,2)
    tube('rg',[(w-.16+.07*math.cos(a),-.10,h*.46+.07*math.sin(a)) for a in np.linspace(0,6.2832,20)],[.012,.012],ir,g,0,0,na=8,n=40);return g
def cow7(fat,col,**k):
    B=Quad('cow',1.,col=col,fat=fat);return [B]+[Quad('cow',src=B) for _ in range(6)]
def palace(loc=(0,0,0),s=1.,open_=False):
    # Egyptian palace front: two sloping towers, a tall gate, coloured cornice, flag poles
    g=empty(loc);w1=smat('#e3bf90',.92,.9,.4,.04,.15);w2=smat('#d2a878',.92,.9,.4,.04,.15);tl=plain('#2f7f86',.7,20,.2);gd=plain('#d9a441',.5,20,.2);rd_=plain('#b5452f',.7,20,.2);dk=plain('#4a2f1c',.85,10,.4)
    def tower(x):
        W,D,H=4.4,2.4,6.4;k=.80;V=[(-W/2,-D/2,0),(W/2,-D/2,0),(W/2,D/2,0),(-W/2,D/2,0),(-W/2*k,-D/2*k,H),(W/2*k,-D/2*k,H),(W/2*k,D/2*k,H),(-W/2*k,D/2*k,H)];o=poly('tw',np.array(V)+[x,0,0],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],w1,smooth=False,par=g);b=o.modifiers.new('b','BEVEL');b.width=.05;b.segments=3
        for z,hh,m,e in((H+.10,.22,tl,.30),(H+.32,.26,gd,.62),(H+.52,.16,w1,.74)): o=boxm((x,0,z),(W*k+e,D*k+e,hh),m,.03);o.parent=g
        for z,m in((1.15,rd_),(1.32,gd)): q=1-.20*z/H;o=boxm((x,0,z),(W*q+.03,D*q+.03,.09),m,.01);o.parent=g
        for i in(-1,1):
            for z in(2.6,4.2): q=1-.20*z/H;o=boxm((x+i*.85,-D/2*q+.02,z),(.46,.16,.78),dk,.02);o.parent=g
    tower(-3.55);tower(3.55)
    o=boxm((0,.1,4.35),(2.95,1.9,1.1),w2,.04);o.parent=g;o=boxm((0,.1,5.0),(3.1,2.1,.24),tl,.03);o.parent=g
    for q in(-1,1): o=boxm((q*1.24,.1,1.9),(.30,1.9,3.8),w2,.03);o.parent=g
    for i,x in enumerate((-9.5,9.5)): o=boxm((x,.3,1.75),(8.2,1.2,3.5),w2,.05);o.parent=g;o=boxm((x,.3,3.55),(8.3,1.35,.22),tl,.03);o.parent=g
    if not open_:
        for q in(-1,1): d=pdoor((0,-.35,0),1.08,3.75,g);d.scale=(q,1,1);d.location=(-1.09*q,-.35,0)
    else: o=boxm((0,1.0,1.9),(2.4,.1,3.8),emat((1,.70,.38),1.3),.01);o.parent=g
    g.scale=(s,)*3;return g
def river(y0,y1,H=-.12,x=300): return poly('river',np.array([(-x,y0,H),(x,y0,H),(x,y1,H),(-x,y1,H)],float),[(0,1,2,3)],plain('#3f86a0',.10,.5,.25,.12,.05))
def tableau(): pass
CARV=dict(tunic='#efe0c0',cloak='#b9792f',seed=51,s=1.04,hat='tail',hatc='#c9503a',belt='#5a3a22')
CARV2=dict(tunic='#e6d5b4',cloak='#3f6a72',seed=52,s=.98,hat='wrap',hatc='#d9c08a',belt='#6b4527')
CARV3=dict(tunic='#eadcc4',cloak='#7a5230',seed=53,s=1.0,hat='tail',hatc='#5f7a4a',belt='#3a2a1e')
PHR=dict(tunic='#f6efe0',cloak='#23568a',seed=54,s=1.10,hat='cap',hatc='#d9a441',hat2='#23568a',belt='#d9a441')
FATH=dict(tunic='#f6ecd8',cloak='#2f7f78',seed=55,s=1.03,hat='wrap',hatc='#f1e4c8',belt='#b5452f')
GUARD=dict(tunic='#f1e2c4',cloak='#a5452f',seed=57,s=1.06,hat='cap',hatc='#8a3a2a',hat2='#d9a441',belt='#4a2f1c')
ADV=[dict(tunic='#f6efe0',cloak=c,seed=60+i,s=s,hat=h,hatc=k,belt='#7a4c2c') for i,(c,s,h,k) in enumerate((('#7a5a8c',1.02,'wrap','#efe2c8'),('#b5713a',.97,'cap','#7a3f22'),('#4f7a5a',1.05,'wrap','#d9c69a'),('#8d4a5a',.99,'cap','#5e2b38')))]
EGK=dict(tunic='#fbf3e2',cloak='#e0a03c',seed=56,s=.70,hat='tail',hatc='#3f8f96',belt='#b5452f')
ekid=lambda *a,**k:Act(EGK,*a,**k)
def carried(a,sc=.72):
    # a full sack on the right shoulder, held with one hand
    o=sackfull((0,0,0),sc,seed=1);o.parent=a.g;o.location=(-.27,.10,.985);o.rotation_euler=(-1.35,.0,.15);return o
CARRY=np.array([.34,-.08,.90,.33,-.17,1.12, 0,.35,1, 0,1,.1],float)
