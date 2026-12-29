from ch import *
HR=np.array([.292,.272,.268])
def matte(col,rough=.62,sss=.25,bump=.0):
    m,t,b=nt('matte');b.inputs['Base Color'].default_value=lin(col)+[1];b.inputs['Roughness'].default_value=rough;b.inputs['Subsurface Weight'].default_value=sss;b.inputs['Subsurface Radius'].default_value=(1,.55,.4);b.inputs['Subsurface Scale'].default_value=.03
    if bump: noisebump(t,b,60,bump,.003)
    return m
def glow(col=(1,.90,.66),e=3.6):
    m,t,b=nt('eyeglow');b.inputs['Base Color'].default_value=(1,1,1,1);b.inputs['Emission Color'].default_value=(*col,1);b.inputs['Emission Strength'].default_value=e;return m
def mitt(par,loc,d,palm,side,mat,curl=.35,sc=.115):
    def fn(P):
        h=ell(P,(0,0,-.42),(.36,.22,.46));p=np.array([0,-.0,-.62]);an=curl*.6
        for k in range(2):
            q=p+.3*np.array([0,-math.sin(an),-math.cos(an)]);x=np.clip(P[...,0],-.11,.11);Q=np.stack([P[...,0]-x,P[...,1],P[...,2]],-1);h=smin(h,cap(Q,p,q,.215-.03*k,.185-.03*k),.12);p=q;an+=curl
        h=smin(h,cap(P,(-.22,-.05,-.34),(-.47,-.17,-.70),.14,.115),.1);return smin(h,cap(P,(0,0,-.1),(0,0,.6),.2,.2),.15)
    v,f=iso(fn,(-.8,-1,-1.6),(.6,.4,.6),70);v=v*np.array([side,1,1]);f=f[:,::-1] if side<0 else f
    from mathutils import Matrix
    o=poly('mitt',v,f,mat,par=par);z=-Vector(d).normalized();y=-Vector(palm);y=(y-z*y.dot(z)).normalized();x=y.cross(z);o.matrix_local=Matrix.Translation(loc)@Matrix((x,y,z)).transposed().to_4x4()@Matrix.Scale(sc,4);return o
def patch(cx,cz,rx,rz,mat,par,lift=1.006):
    V=[];F=[];na,nr=56,10
    for i in range(nr+1):
        for j in range(na):
            a=j/na*6.2832;k=i/nr;az=cx+rx*k*math.cos(a);el=cz+rz*k*math.sin(a);e=lift-(.006*(k>.95));V.append((HR[0]*math.sin(az)*math.cos(el)*e,-HR[1]*math.cos(az)*math.cos(el)*e,HR[2]*math.sin(el)*e))
    for i in range(nr):
        for j in range(na): F.append((i*na+j,(i+1)*na+j,(i+1)*na+(j+1)%na,i*na+(j+1)%na))
    return poly('eye',np.array(V),np.array(F),mat,par=par)
def band(par,mat,z0,z1,off0,off1,tilt=0,seed=0,wr=.0,thick=.016,close=False):
    n,m=36,160;V=[]
    for i in range(n):
        k=i/(n-1);z=z0+(z1-z0)*k
        if close: el=math.asin(np.clip(z0,-1,1))+(math.pi/2-.001-math.asin(np.clip(z0,-1,1)))*k;z=math.sin(el)
        c=math.sqrt(max(0,1-z*z));o_=off0+(off1-off0)*k+(.045*math.sin(k*3.14159) if not close else 0)
        for j in range(m):
            a=j/m*6.2832;w=1+o_+wr*math.sin(k*17+a*2+seed)*.5+wr*math.sin(a*3+k*9+seed);V.append((HR[0]*c*math.cos(a)*w,HR[1]*c*math.sin(a)*w,HR[2]*z*(1+o_)))
    F=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(n-1) for j in range(m)]
    o=poly('band',np.array(V),np.array(F),mat,par=par);o.rotation_euler=(tilt,0,0);s=o.modifiers.new('t','SOLIDIFY');s.thickness=thick;s.offset=1;b=o.modifiers.new('b','BEVEL');b.width=.005;b.segments=3;return o
DOLLS=[]
def patchv(cx,cz,rx,rz,lift=1.006):
    a=np.tile(np.arange(56)/56*6.2832,11);k=np.repeat(np.arange(11)/10,56);az=cx+rx*k*np.cos(a);el=cz+rz*k*np.sin(a);e=lift-.006*(k>.95);return np.stack([HR[0]*np.sin(az)*np.cos(el)*e,-HR[1]*np.cos(az)*np.cos(el)*e,HR[2]*np.sin(el)*e],1).astype('f4')
def setmitt(m,loc,d,palm,side,sc=.115):
    from mathutils import Matrix
    z=-Vector(d).normalized();y=-Vector(palm);y=(y-z*y.dot(z)).normalized();x=y.cross(z);m.matrix_local=Matrix.Translation(loc)@Matrix((x,y,z)).transposed().to_4x4()@Matrix.Scale(sc,4)
def arm(D_,i,elbow,wrist,hdir,palm):
    g,cm,tm=D_['g'],D_['cm'],D_['tm'];q=(-1,1)[i]
    for ob in D_['arm'][i]: me=ob.data;bpy.data.objects.remove(ob);bpy.data.meshes.remove(me)
    p=[(q*.10,0,1.0),(q*.165,0,.965),(q*elbow[0],elbow[1],elbow[2]),(q*wrist[0],wrist[1],wrist[2])];a=tube('sleeve',p,[.055,.078,.072,.074,.092],cm,g,.03,D_['ph']+i*3,na=36,n=64)
    d=(Vector(p[-1])-Vector(p[-2])).normalized();e0=Vector(p[-1])-d*.05;b=tube('cuff',[e0,e0+d*.035,e0+d*.075],[.062,.064,.066],tm,g,.0,0,na=36,n=12);D_['arm'][i]=[a,b];setmitt(D_['mitt'][i],Vector(p[-1])+d*.012,hdir,palm,-q)
def eyes(D_,gx,gz,bl):
    for q,e in zip((-1,1),D_['eyes']): e.data.vertices.foreach_set('co',patchv(q*.315+gx,-.10+gz,.158*(1+.12*(1-bl)),.235*max(bl,.07)).ravel());e.data.update()
def doll(o,loc,rz):
    D_=dict(o=o,arm=[[],[]],mitt=[],eyes=[]);DOLLS.append(D_)
    g=bpy.data.objects.new('p',None);bpy.context.collection.objects.link(g);g.location=loc;g.rotation_euler=(0,0,rz);g.scale=(o.get('s',1),)*3;ph=o.get('seed',0);body=matte('#eee0cf')
    def fold(k):
        def f(t,a,z):
            low=np.clip((.72-z)/.7,0,1);return k*low**.9*(.055*np.sin(6*a+ph)+.035*np.sin(11*a+ph*2+z*2)+.012*np.sin(19*a+ph))
        return f
    tm=cloth(o['tunic'],1.4);cm=cloth(o['cloak'],1.2);D_.update(g=g,cm=cm,tm=tm,ph=ph,loc=loc,rz=rz)
    lathe('tunic',[(.05,.275,.86),(.3,.24,.86),(.6,.205,.84),(.8,.185,.82),(.95,.165,.8),(1.03,.12,.86),(1.07,.085,.95),(1.095,.08,.98)],tm,fold=fold(1),par=g,thick=.01)
    lathe('cloak',[(.075,.335,.88),(.35,.285,.88),(.65,.24,.87),(.85,.215,.86),(.97,.188,.85),(1.04,.142,.9),(1.085,.112,1.),(1.115,.105,1.02)],cm,fold=lambda t,a,z:fold(1.1)(t,a+.7,z),gap=lambda z:.36+.22*np.clip((.95-z)/.9,0,1)+.02*math.sin(z*8+ph),par=g,thick=.017)
    if o.get('belt'): lathe('belt',[(.66,.206,.86),(.675,.216,.86),(.725,.212,.86),(.74,.2,.86)],plain(o['belt'],.6,30,.3),par=g,nz=16,thick=.012)
    for i,q in enumerate((-1,1)):
        ar=o.get('arms',[None,None])[i] or [(.235,.01,.80),(.215,-.10,.60)];p=[(q*.10,0,1.0),(q*.165,0,.965)]+[(q*a,b,c) for a,b,c in ar]
        s1=tube('sleeve',p,[.055,.078,.072,.074,.092],cm,g,.03,ph+i*3);d=Vector(p[-1])-Vector(p[-2]);D=d.normalized();e0=Vector(p[-1])-D*.05;s2=tube('cuff',[e0,e0+D*.035,e0+D*.075],[.062,.064,.066],tm,g,.0,ph,n=20);D_['arm'][i]=[s1,s2]
        up=D.z>.3;pd=o.get('palm',[None,None])[i] or ((0,-1,.1) if up else (-q,-.25,0));D_['mitt'].append(mitt(g,Vector(p[-1])+D*.012,Vector(o.get('hdir',[None,None])[i] or D),pd,-q,body,o.get('curl',[.35,.35])[i]))
        v,f=iso(lambda P:smin(ell(P,(0,-.35,0),(.5,.72,.36)),ell(P,(0,.15,.1),(.42,.5,.42)),.25),(-.7,-1.3,-.45),(.7,.8,.7),40);sh=poly('foot',v,f,matte('#e9dccb') if not o.get('shoe') else plain(o['shoe'],.6,25,.3),par=g);sh.scale=(.14,)*3;sh.location=(q*.105,-.13,.05);D_.setdefault('feet',[]).append(sh)
    if o.get('bag'):
        v,f=iso(lambda P:smin(ell(P,(0,0,0),(.8,.45,.85)),cap(P,(0,0,.7),(0,0,1.05),.3,.42),.2),(-1.2,-1,-1.2),(1.2,1,1.6),50);bg=poly('bag',v,f,cloth('#9a7045',.7),par=g);bg.scale=(.12,)*3;bg.location=(.30,-.04,.50)
        tube('strap',[(.29,-.07,.62),(.19,-.21,.80),(.03,-.195,.96),(-.09,-.11,1.075),(-.10,.09,1.075),(.1,.2,.9),(.3,.05,.63)],[.011]*3,plain('#6b4527'),g,.0,1,na=10,n=80)
    lathe('neck',[(1.02,.07,1),(1.18,.066,1)],body,par=g,nz=8,na=48)
    h=bpy.data.objects.new('head',None);bpy.context.collection.objects.link(h);h.parent=g;h.location=(0,-.005,1.372);h.rotation_euler=o.get('hrot',(0,0,0))
    v,f=iso(lambda P:ell(P,(0,0,0),(1,1,1))+.02*np.clip(-P[...,2],0,1)*0,(-1.1,)*3,(1.1,)*3,90);hd=poly('headmesh',v*HR,f,body,par=h);md=hd.modifiers.new('s','SMOOTH');md.iterations=6
    D_['h']=h;gz=o.get('gaze',(0,0));bl=o.get('blink',1.)
    ge=glow();
    for q in(-1,1): D_['eyes'].append(patch(q*.315+gz[0],-.10+gz[1],.158,.235*bl,ge,h))
    D_['ge']=ge
    hat=o.get('hat','cap');hm_=cloth(o['hatc'],1.6)
    if hat=='cap':
        band(h,hm_,.40,1,.035,.05,.12,close=True);st_=cloth(o.get('hat2','#e2c27a'),2.)
        for z_ in(.45,.62): 
            c=math.sqrt(1-z_*z_);a=np.linspace(0,6.2832,160);r_=tube('st',np.stack([HR[0]*c*1.095*np.cos(a),HR[1]*c*1.095*np.sin(a),np.full(160,HR[2]*z_*1.05)],1),[.006,.006],st_,h,0,0,na=8,n=200);r_.rotation_euler=(.12,0,0)
    else:
        band(h,hm_,.45,1,.04,.05,.12,close=True)
        for k,(z0,z1,t_) in enumerate(((.36,.54,.22),(.50,.68,.05),(.64,.82,.24),(.44,.62,-.06),(.76,.91,.10))): band(h,hm_,z0,z1,.055+.010*k,.075+.010*k,t_,k*2.1,.016,.026)
        if hat=='tail': 
            tl=tube('tail',[(.17,.20,.10),(.22,.23,-.05),(.21,.21,-.25),(.19,.23,-.42)],[.05,.06,.07,.075],hm_,h,.05,1);tl.scale=(1,1,1)
    return g
