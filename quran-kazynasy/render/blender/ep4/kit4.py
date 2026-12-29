# set pieces for episode 4: a living sea with foam and shore, a clinker-built fishing boat, a sparrow, a fish and its basket, a leaning wall, doors
def fs(o,co): o.data.vertices.foreach_set('co',np.asarray(co,'f4').ravel());o.data.update()
def seamat(deep,shal,foam='#fbf4ec',rough=.09,haze=(1,.66,.50),hz=(60,520,.62),he=.80,bump=.20):
    m,t,b=nt('sea');L=t.links
    def M(op,*a):
        n=N(t,'ShaderNodeMath',operation=op)
        for q,x in zip(n.inputs,a):
            if hasattr(x,'node'): L.new(x,q)
            else: q.default_value=x
        return n.outputs[0]
    sh=N(t,'ShaderNodeAttribute',attribute_name='sh').outputs['Fac'];fo=N(t,'ShaderNodeAttribute',attribute_name='fo').outputs['Fac'];tw=N(t,'ShaderNodeAttribute',attribute_name='tw').outputs['Fac']
    tc=N(t,'ShaderNodeTexCoord');mp=N(t,'ShaderNodeMapping');L.new(tc.outputs['Object'],mp.inputs[0]);s_=[]
    for sc,w in((1.1,.6),(3.7,.4)):
        n=N(t,'ShaderNodeTexNoise',noise_dimensions='4D');n.inputs['Scale'].default_value=sc;n.inputs['Detail'].default_value=2.5;n.inputs['Distortion'].default_value=.6;L.new(mp.outputs[0],n.inputs['Vector']);s_.append(n)
    h=M('ADD',M('MULTIPLY',s_[0].outputs[0],.75),M('MULTIPLY',s_[1].outputs[0],.25));cd=N(t,'ShaderNodeCameraData');vd=cd.outputs['View Distance'];bs=M('MULTIPLY',M('POWER',M('DIVIDE',14.,M('ADD',vd,14.)),2.6),bump*1.25)
    bp=N(t,'ShaderNodeBump');bp.inputs['Distance'].default_value=.30;L.new(bs,bp.inputs['Strength']);L.new(h,bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal'])
    def mix(f,a,c):
        x=N(t,'ShaderNodeMix',data_type='RGBA');L.new(f,x.inputs[0])
        for q,v in((6,a),(7,c)):
            if hasattr(v,'node'): L.new(v,x.inputs[q])
            else: x.inputs[q].default_value=lin(v)+[1]
        return x.outputs[2]
    vo=N(t,'ShaderNodeTexVoronoi',feature='SMOOTH_F1');vo.inputs['Scale'].default_value=5.;n3=N(t,'ShaderNodeTexNoise');n3.inputs['Scale'].default_value=2.2;L.new(mp.outputs[0],n3.inputs['Vector']);ad=N(t,'ShaderNodeVectorMath',operation='MULTIPLY_ADD');L.new(n3.outputs[1],ad.inputs[0]);ad.inputs[1].default_value=(.5,.5,.5);L.new(mp.outputs[0],ad.inputs[2]);L.new(ad.outputs[0],vo.inputs['Vector'])
    fr=N(t,'ShaderNodeMapRange',interpolation_type='SMOOTHSTEP');L.new(M('ADD',fo,M('MULTIPLY',M('SUBTRACT',vo.outputs[0],.42),.9)),fr.inputs[0]);fr.inputs[1].default_value=.42;fr.inputs[2].default_value=.62;f=M('MULTIPLY',fr.outputs[0],M('MINIMUM',M('MULTIPLY',fo,3.),1.))
    c=mix(sh,deep,shal)
    if TWO[0]: c=mix(tw,c,TWO[0])
    c=mix(f,c,foam);L.new(c,b.inputs['Base Color']);L.new(M('ADD',rough,M('MULTIPLY',f,.6)),b.inputs['Roughness']);b.inputs['IOR'].default_value=1.33
    o=next(n for n in t.nodes if n.type=='OUTPUT_MATERIAL');q=N(t,'ShaderNodeMapRange',interpolation_type='SMOOTHERSTEP');q.inputs[1].default_value=hz[0];q.inputs[2].default_value=hz[1];q.inputs[4].default_value=hz[2];L.new(vd,q.inputs[0]);e=N(t,'ShaderNodeEmission');e.inputs[0].default_value=[*haze,1];e.inputs[1].default_value=he;x=N(t,'ShaderNodeMixShader');L.new(q.outputs[0],x.inputs[0]);L.new(b.outputs[0],x.inputs[1]);L.new(e.outputs[0],x.inputs[2]);L.new(x.outputs[0],o.inputs[0])
    m['b']=b.name;return m,s_,mp,e
TWO=[None]
def _ax(c,near,far,n):
    # fine steps round c, growing outwards
    u=np.linspace(-1,1,n);k=np.arcsinh(far/near)
    return c+near*np.sinh(u*k)
class Sea:
    # sum of rounded swells; crest foam, wash on the shore, dents round boats
    def __init__(s,c=(0,0),near=3.,far=900,n=(300,300),y0=None,amp=1.,H=None,deep='#1f6f86',shal='#79c9bd',wd=.5,z=0.,seed=3,ch=1.,two=None,**k):
        s.x=_ax(c[0],near,far,n[0]);s.y=_ax(c[1],near,far,n[1])
        if y0 is not None: s.y=np.unique(np.maximum(s.y,y0))
        s.X,s.Y=np.meshgrid(s.x,s.y,indexing='ij');s.H=H(s.X,s.Y) if H else None;s.z=z;s.amp=amp;s.ch=ch;r=random.Random(seed);s.W=[]
        dx=np.maximum(np.gradient(s.x)[:,None]*np.ones_like(s.Y),np.gradient(s.y)[None,:]*np.ones_like(s.X))
        for l,a in((14.,.16),(9.3,.11),(6.1,.075),(4.1,.050),(2.7,.030),(1.7,.017),(1.1,.009)):
            for _ in(0,1): d=wd+r.uniform(-.75,.75);q=6.2832/l*r.uniform(.88,1.12);s.W.append((a*r.uniform(.7,1.),q,math.cos(d),math.sin(d),r.uniform(0,6.28),math.sqrt(9.8*q)*.62,np.clip(l/(dx*5.)-.8,0,1)))
        s.dep=np.clip((s.z-s.H)/1.1,0,1) if H else None;s.two=two
        s.M,s.ns,s.mp,s.e=seamat(deep,shal,**k);nx,ny=s.X.shape;ix=np.arange(nx*ny).reshape(nx,ny);s.o=poly('sea',np.column_stack([s.X.ravel(),s.Y.ravel(),0*s.X.ravel()]),np.stack([ix[:-1,:-1],ix[1:,:-1],ix[1:,1:],ix[:-1,1:]],-1).reshape(-1,4),s.M)
        for a in('sh','fo','tw'): s.o.data.attributes.new(a,'FLOAT','POINT')
        if two is not None: s.o.data.attributes['tw'].data.foreach_set('value',np.asarray(two(s.X,s.Y),'f4').ravel())
        s.boats=[];s.dents=[]
    def h(s,x,y,t,full=False):
        # height at points (for things that float)
        x=np.asarray(x,float);y=np.asarray(y,float);z=0*x
        for a,k,cx,cy,p,w,g in s.W:
            f=(k*(cx*x+cy*y)-w*t+p);z=z+a*(np.exp(1.0*(np.cos(f)-1))*1.75-.80)*(g if full else 1.)
        return z*s.amp
    def at(s,t):
        X,Y=s.X,s.Y;Z=s.h(X,Y,t,True);DX=0*X;DY=0*X
        for a,k,cx,cy,p,w,g in s.W[:8]: f=(k*(cx*X+cy*Y)-w*t+p);q=-s.ch*a*s.amp*np.sin(f)*g*.8;DX+=q*cx;DY+=q*cy
        fo=np.clip((Z/s.amp-.44)/.40,0,1)*np.clip(s.amp,0,1)*.62*np.clip(1.4-np.hypot(X-s.x.mean(),Y)/160,.0,1) if s.amp>.05 else 0*X;sh=np.clip(.16+.45*Z/max(s.amp,.3),0,.45)*.8
        if s.H is not None:
            d=s.dep;Z=Z*(.18+.82*d)+.045*(1-d)*np.sin(t*1.25+.35*X+.7*np.sin(X*.23));DX*=d;DY*=d;w=s.z+Z-s.H;sh=np.maximum(sh,np.clip(1-w/1.15,0,1)**1.3);fo=np.maximum(fo,np.exp(-(w/.075)**2)*.95+.55*np.exp(-((w-.24-.05*np.sin(t*1.25+X*.4))/.05)**2))
        Z=Z+s.z
        for b in s.boats:
            R=np.array(b.g.matrix_basis.to_3x3().inverted());l=b.g.location;P=np.stack([X+DX-l.x,Y+DY-l.y,Z-l.z],-1)@R.T;zb=b.under(P[...,0],P[...,1]);ins=zb<9;Z=np.where(ins&(P[...,2]>zb-.03),Z-(P[...,2]-zb+.03),Z);r=b.rim(P[...,0],P[...,1]);fo=np.maximum(fo,.62*np.exp(-(np.maximum(r-.04,0)/.10)**2)*b.foam*(r>-.10))
        for f in s.dents: Z,fo=f(t,X+DX,Y+DY,Z,fo)
        fs(s.o,np.stack([X+DX,Y+DY,Z],-1));A_=s.o.data.attributes;A_['sh'].data.foreach_set('value',np.clip(sh,0,1).astype('f4').ravel());A_['fo'].data.foreach_set('value',np.clip(fo,0,1).astype('f4').ravel());s.o.data.shade_smooth()
        for n,v in zip(s.ns,(.22,.45)): n.inputs['W'].default_value=t*v
    def tilt(s,x,y,t,d=1.2): return float(s.h(x,y,t)),float((s.h(x+d,y,t)-s.h(x-d,y,t))/(2*d)),float((s.h(x,y+d,t)-s.h(x,y-d,t))/(2*d))
WDC=('#8a5a34','#7a4d2b','#966540','#704526')
class Boat:
    # clinker boat; bow towards -y. L half length, W half width. hole = opening in one bottom plank
    def __init__(s,L=2.6,W=.86,D=.80,mast=True,cols=WDC,sail='#ead9b8',hole=False,foam=1.,stripe='#2f7f86',nst=7,inside=True,patch=False):
        s.L,s.W,s.D=L,W,D;s.g=empty();s.foam=foam;ms=[plain(c,.72,9,.55,.22,.012) for c in cols];dk=plain('#4f3220',.75,10,.5);s.ms=ms;st=plain(stripe,.65,16,.3);s.pl=None;nu=64;u=np.linspace(-1,1,nu)
        for q in(-1,1):
            for k in range(nst):
                v=np.array([k/nst-.012,(k+.5)/nst,(k+1)/nst+.030]);v=np.clip(v,0,1.0)
                P=np.stack([s.sec(u,np.full(nu,x),off=o) for x,o in zip(v,(-.004,.004,.020))],1);P[...,0]*=q;ix=np.arange(nu*3).reshape(nu,3);F=np.stack([ix[:-1,:-1],ix[1:,:-1],ix[1:,1:],ix[:-1,1:]],-1).reshape(-1,2,4)
                keep=np.ones(nu-1,bool)
                if hole and q==1 and k==(2 if hole is True else 1): keep[(u[:-1]>-.13)&(u[1:]<.135)]=False
                o=poly('strake',P.reshape(-1,3),F[:(nu-1)*2].reshape(-1,4) if keep.all() else F.reshape(nu-1,2,4)[keep].reshape(-1,4),st if k==nst-1 else ms[(k*2+(q>0))%4],par=s.g);m=o.modifiers.new('t','SOLIDIFY');m.thickness=.032;m.offset=0
                if not keep.all():
                    i=np.flatnonzero(~keep);Q=P[i[0]:i[-1]+2];c=Q.reshape(-1,3).mean(0);n=len(Q);jx=np.arange(n*3).reshape(n,3);s.pl=poly('loose',(Q-c).reshape(-1,3),np.stack([jx[:-1,:-1],jx[1:,:-1],jx[1:,1:],jx[:-1,1:]],-1).reshape(-1,4),ms[2],par=s.g);m=s.pl.modifiers.new('t','SOLIDIFY');m.thickness=.034;m.offset=0;s.pl.location=c;s.pc=Vector(c)
        for q in(-1,1): tube('gun',[tuple(s.sec(np.array([x]),np.array([1.]),.02)[0]*[q,1,1]) for x in np.linspace(-1,1,25)],[.038,.045,.038],dk,s.g,0,0,na=12,n=110)
        tube('keel',[(0,y,s.keel(y/L)-.03) for y in np.linspace(-L,L,21)],[.045,.05,.045],dk,s.g,0,0,na=10,n=90)
        for q in(-1,1):
            z0=s.keel(1.)-.03;tube('stem',[(0,q*L*.985,z0),(0,q*L*1.02,z0+.22),(0,q*(L*1.035+.02),s.top(1.)+.02),(0,q*(L*1.02+.02),s.top(1.)+.20)],[.055,.058,.055,.045],dk,s.g,0,0,na=14,n=40)
        if inside:
            for x in np.linspace(-.80,.80,9):
                if hole and abs(x)<.14: continue
                v=np.linspace(0,1,14);A_=s.sec(np.full(14,x),v,-.040);tube('rib',[tuple(p*[-1,1,1]) for p in A_[::-1]]+[tuple(p) for p in A_[1:]],[.026,.030,.026],dk,s.g,0,0,na=8,n=70)
            for x in((-.52,.10,.62) if not hole else (-.62,.62)): w=s.wat(x,s.D*.60);o=boxm((0,x*L,s.keel(x)+.42*D/.8+.03),(2*w-.02,.25,.045),ms[0],.012);o.parent=s.g
        s.sl=None
        if mast:
            cyl((0,-.10*L,.06),(0,-.10*L,3.55),.052,dk,.036,par=s.g);s.yd=empty((0,-.10*L-.075,3.25),s.g);cyl((-1.35,0,0),(1.35,0,0),.030,dk,.030,par=s.yd);n,k=34,30;s.su,s.sv=np.meshgrid(np.linspace(-1,1,n),np.linspace(0,1,k),indexing='ij');ix=np.arange(n*k).reshape(n,k);s.sl=poly('sail',np.zeros((n*k,3)),np.stack([ix[:-1,:-1],ix[1:,:-1],ix[1:,1:],ix[:-1,1:]],-1).reshape(-1,4),cloth(sail,1.4),par=s.yd);m=s.sl.modifiers.new('t','SOLIDIFY');m.thickness=.012
            RP=plain('#c9a56a',.85,60,.6);s.rg=[tube('stay',[(0,-.10*L,3.45),(q*.0,y,z)],[.010,.010],RP,s.g,0,0,na=6,n=6) if 0 else cyl((0,-.10*L,3.45),(x,y,z),.009,RP,n=8,par=s.g) for x,y,z in((0,-L*1.0,s.top(1)+.12),(0,L*.99,s.top(1)+.12))]
            s.sail(0,.0)
    def keel(s,u): return .02+.34*s.D*np.abs(u)**4.2
    def top(s,u): return s.D*(1+.42*np.abs(u)**2.6)
    def hw(s,u): return s.W*np.clip(1-np.abs(u)**2.5,0,1)**.82+.006
    def sec(s,u,v,off=0.):
        a=np.minimum(v*1.5708,1.5707);w=s.hw(u);x=w*np.sin(a)**.82;z=s.keel(u)+(s.top(u)-s.keel(u))*(1-np.cos(a)**.86);return np.stack([x+off*np.sin(a),u*s.L,z-off*np.cos(a)],-1)
    def under(s,x,y):
        # underside height at local (x,y); 99 outside the hull
        u=y/s.L;w=s.hw(np.clip(u,-1,1));r=np.clip(np.abs(x)/w,0,1);a=np.arcsin(r**(1/.82));k=s.keel(u);z=k+(s.top(u)-k)*(1-np.cos(a)**.86);return np.where((np.abs(u)<1)&(np.abs(x)<w*.999),z,99.)
    def wat(s,u,z):
        v=np.linspace(0,1,80);p=s.sec(np.full(80,u),v);return float(np.interp(z,p[:,2],p[:,0]))
    def rim(s,x,y):
        # rough distance from the hull at the waterline
        u=np.clip(y/s.L,-.97,.97);return np.maximum(np.abs(x)-s.hw(u)*.86,(np.abs(y)-s.L*.97))
    def sail(s,t,k=1.,wind=1.):
        # k 0 furled on the yard .. 1 fully down
        if s.sl is None: return
        u,v=s.su,s.sv;Lz=2.05*k+.10;w=1.28*(1-.10*v*k);x=u*w;z=-v*Lz-.03;b=wind*k*(.42*np.sin(v*3.0)*(1-u**2*.75)+.03*np.sin(t*2.1+v*5+u*2));f=(1-k)*.055*np.sin(v*23+u*3);y=-b-f*1.3-.02;a=v*9.4;r_=.062+.004*a/1.6+.013*np.sin(u*16)*np.sin(u*5+1);q=sm(0.,.22,k);y=y*q+(1-q)*(r_*np.sin(a)-.0);z=z*q+(1-q)*(r_*np.cos(a)-.035);fs(s.sl,np.stack([x,y,z],-1));s.sl.data.shade_smooth()
    def at(s,t,x,y,rz=0,sea=None,dz=-.24,pit=0.,roll=0.,k=1.):
        z=gx=gy=0.
        if sea is not None: z,gx,gy=sea.tilt(x,y,t);z+=sea.z
        c,n=math.cos(rz),math.sin(rz);lx=c*gx+n*gy;ly=-n*gx+c*gy;s.g.location=(x,y,z+dz);s.g.rotation_euler=(math.atan(ly*.75*k)+pit+.012*math.sin(t*1.1),-math.atan(lx*.75*k)+roll+.022*math.sin(t*.9+1),rz);bpy.context.view_layer.update()
def cluster(par,mat,items,name='feathers'):
    # many flat feathers in one mesh: (base, direction, normal, length, width)
    V=[];F=[];pr=((0,.10),(.18,.62),(.45,1.),(.72,.96),(.90,.62),(1.,.10))
    for p,d,n,l,w in items:
        d=np.array(d,float);d/=np.linalg.norm(d);n=np.array(n,float);n-=d*(n@d);n/=np.linalg.norm(n);u=np.cross(d,n);p=np.array(p,float);i=len(V)
        for a,b in pr:
            for q in(-1,0,1): V.append(p+d*l*a+u*q*w*b*.5+n*(.10*w*(1-q*q)-.06*l*a*a))
        F+=[(i+3*j+c,i+3*j+c+1,i+3*j+c+4,i+3*j+c+3) for j in range(5) for c in(0,1)]
    o=poly(name,np.array(V),F,mat,par=par);m=o.modifiers.new('t','SOLIDIFY');m.thickness=.0025;return o
class Sparrow:
    # house sparrow about one unit long (scale it down): grey crown, chestnut sides, black bib, layered folded wings
    def __init__(s,sc=.16):
        s.sc=sc;s.g=empty();s.b=empty((0,0,0),s.g);br=plain('#9a6238',.8,24,.4);cr=plain('#e9dcc6',.85,24,.3);gy=plain('#8c8378',.8,24,.3);bk=plain('#2c211c',.7,24,.3);tan=plain('#c79a68',.8,24,.35);wh=plain('#f6ecdc',.8,24,.2);bl=plain('#4a423c',.35,20,.1);lg=plain('#d09a72',.6,30,.4)
        body=lambda P:smin(smin(ell(P,(0,.02,0),(.205,.30,.205)),ell(P,(0,-.14,.10),(.165,.18,.165)),.10),ell(P,(0,.27,-.01),(.095,.17,.085)),.12);v,f=iso(body,(-.35,-.5,-.35),(.35,.6,.4),110);poly('sbody',v,f,cr,par=s.b)
        def shell(cond,m,o=.007,n=100): v,f=iso(lambda P:smax(body(P)-o,cond(P),.016),(-.35,-.5,-.35),(.35,.6,.4),n);poly('sshell',v,f,m,par=s.b)
        shell(lambda P:.06-.35*np.clip(P[...,1]-.05,0,1)-P[...,2]+.30*np.clip(-.05-P[...,1],0,1),tan)
        s.h=empty((0,-.20,.235),s.b);hd=lambda P:smin(ell(P,(0,0,0),(.150,.158,.145)),ell(P,(0,.05,-.09),(.12,.12,.11)),.07);bx=((-.25,)*3,(.25,)*3);v,f=iso(hd,*bx,90);poly('shead',v,f,wh,par=s.h)
        def cap_(cond,m,o,n=100): v,f=iso(lambda P:smax(hd(P)-o,cond(P),.010),*bx,n);poly('scap',v,f,m,par=s.h)
        cap_(lambda P:.075-P[...,2]+.6*np.clip(np.abs(P[...,0])-.055,0,1),gy,.008);cap_(lambda P:np.maximum(.030-P[...,2]+.35*np.clip(-P[...,1],0,1),np.maximum(-P[...,1]-.075,.055-np.abs(P[...,0]))),br,.006);cap_(lambda P:np.maximum(P[...,2]+.035,np.maximum(P[...,1]+.055,np.abs(P[...,0])-.062)),bk,.007)
        for q in(-1,1): v,f=iso(lambda P:smax(hd(P)-.006,ell(P,(q*.115,-.090,.022),(.046,.052,.043)),.008),*bx,90);poly('seye',v,f,bk,par=s.h)
        for z,q,m in((.004,1,bl),(-.022,-1,bl)): v,f=iso(lambda P:smax(ell(P,(0,0,0),(.052,.115,.040)),-q*P[...,2]-.002,.006),(-.08,-.14,-.06),(.08,.14,.06),50);s.__dict__['bk%d'%(q>0)]=o=poly('beak',v,f,m,par=s.h);o.location=(0,-.150,z)
        ge=glow();s.e=[ball((q*.112,-.098,.022),.030,ge,(.70,.72,1.1),s.h) for q in(-1,1)];s.drop=ball((0,-.262,-.030),.020,plain('#bfe4ee',.03,4,.0),(1,1,1.25),s.h);s.drop.hide_render=True
        s.w=[]
        for q in(-1,1):
            w=empty((q*.165,-.13,.09),s.b);v,f=iso(lambda P:ell(P,(0,.16,-.035),(.044,.235,.120)),(-.12,-.15,-.25),(.12,.5,.2),60);poly('wing',v,f,br,par=w);n=(q,0,.25);I=[((q*.034,.02+.030*i,.060-.028*i),(-q*(.26+.02*i),1,-.12),n,.36-.012*i,.080) for i in range(7)];cluster(w,bk,I);cluster(w,tan,[(np.array(p)+[q*.006,-.012,.008],d,m,l*.94,.046) for p,d,m,l,_ in I]);cluster(w,br,[((q*(.046-.010*(i>2)),-.10+.052*i,.066-.006*i-.044*j),(-q*(.05+.07*i),1,-.12),n,.15,.070) for i in range(5) for j in range(4)]);cluster(w,cr,[((q*.045,.105,.050-.040*j),(-q*.28,1,-.12),n,.045,.034) for j in range(4)]);s.w.append(w)
        s.fw=[]
        for q in(-1,1):
            w=empty((q*.13,-.05,.12),s.b);n=(0,0,1);I=[]
            for i in range(9): a=1.45-.165*i;I.append(((q*(.20+.17*(1-i/8)),-.05+.02*i,0),(q*math.sin(a),math.cos(a),0),n,.34-.014*i,.095))
            for i in range(5): I.append(((q*(.18-.035*i),.0,0),(q*.12,1,0),n,.24,.095))
            cluster(w,bk,I);cluster(w,tan,[(np.array(p)+[0,-.01,.006],d,m,l*.93,.055) for p,d,m,l,_ in I]);cluster(w,br,[((q*(.02+.062*i),-.09+.05*j,.014-.004*j),(q*.35,1,0),n,.14,.085) for i in range(6) for j in range(2)]);s.fw.append(w)
        s.t=empty((0,.36,.0),s.b);cluster(s.t,bk,[((x,0,.004*abs(x)*30),(x*.9,1,-.16),(0,0,1),.30,.060) for x in np.linspace(-.055,.055,6)]);cluster(s.t,tan,[((x,-.01,.012),(x*.9,1,-.16),(0,0,1),.27,.022) for x in np.linspace(-.055,.055,6)])
        for q in(-1,1):
            cyl((q*.075,.02,-.17),(q*.080,-.015,-.335),.014,lg,.012,par=s.g,n=14)
            for a in(-.42,0,.42): tube('toe',[(q*.080,-.015,-.332),(q*.080+math.sin(a)*.05,-.015-math.cos(a)*.05,-.330),(q*.080+math.sin(a)*.09,-.015-math.cos(a)*.09,-.352)],[.012,.011,.006],lg,s.g,0,0,na=8,n=10)
            tube('toe',[(q*.080,-.015,-.332),(q*.080,.04,-.330),(q*.080,.065,-.350)],[.012,.010,.006],lg,s.g,0,0,na=8,n=10)
    def at(s,t,loc,rz=0,yaw=0.,pit=0.,bend=0.,open_=0.,drop=False,fly=0.,pitch=0.):
        # bend: leans down to drink; quick, bird-like head turns come in through yaw
        s.g.location=loc;s.g.rotation_euler=(pitch,0,rz);s.g.scale=(s.sc,)*3;s.b.rotation_euler=(bend,0,0);s.b.location=(0,-.10*bend,-.05*bend);s.b.scale=(1+.010*math.sin(t*5),)*3;s.h.rotation_euler=(pit-.25*bend,.08*math.sin(t*1.7),yaw);s.bk0.rotation_euler=(.30*open_,0,0);s.t.rotation_euler=(.10*math.sin(t*2.3)*max(0,math.sin(t*.9)),0,0);s.drop.hide_render=not drop
        for q,w in zip((-1,1),s.w): w.rotation_euler=(0,0,q*.02*math.sin(t*2))
        for q,w in zip((-1,1),s.fw):
            on=fly>.03
            for c in w.children: c.hide_render=not on
            a=(.10+.85*math.sin(t*62))*min(1,fly*1.3);w.rotation_euler=(.12*math.cos(t*62),-q*a,q*.25*(1-fly));w.scale=(max(.2,fly),)*3
        for w in s.w:
            for c in w.children: c.hide_render=fly>.35
        b=1-max(0,1-abs((t%2.3)-1.9)/.07)
        for e in s.e: e.scale=(.70,.72,1.1*max(b,.08))
class Fish:
    def __init__(s,sc=.42):
        s.g=empty();s.sc=sc;m=plain('#e8a24a',.32,46,.5,.30,.006);bl=plain('#fbe6c4',.4,40,.3);fn=plain('#d9702a',.45,30,.4);n,k=36,28;u=np.linspace(0,1,n);r=.17*np.sin(np.clip(u*1.02+.03,0,1)*3.1416)**.72*(1-.35*u);th=np.linspace(0,6.2832,k,endpoint=False);s.u=u;s.r=r;s.th=th;ix=np.arange(k)
        F=np.array([(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(n-1) for j in range(k)]+[]);s.o=poly('fish',np.zeros((n*k,3)),F,m,par=s.g);s.o.data.materials.append(bl);s.o.data.polygons.foreach_set('material_index',[1 if 3.7<th[f%k]<5.7 else 0 for f in range((n-1)*k)]);s.t=empty((0,.5,0),s.g);V=[(0,-.05,.035),(0,-.05,-.035),(0,.10,-.12),(0,.20,-.20),(0,.13,0),(0,.20,.20),(0,.10,.12)];o=poly('ftail',np.array(V,float),[(0,1,2,3,4,5,6)],fn,par=s.t,smooth=False);q=o.modifiers.new('t','SOLIDIFY');q.thickness=.014
        for V in([(0,-.18,.13),(0,.16,.09),(0,.20,.17),(0,.04,.25),(0,-.10,.23)],[(0,.02,-.13),(0,.18,-.08),(0,.17,-.17)]): o=poly('fin',np.array(V,float),[tuple(range(len(V)))],fn,par=s.g,smooth=False);q=o.modifiers.new('t','SOLIDIFY');q.thickness=.012
        ge=glow()
        for q in(-1,1): ball((q*.085,-.345,.03),.030,ge,(.5,1,1),s.g);o=poly('pfin',np.array([(0,0,0),(q*.10,.09,-.05),(q*.09,.15,-.09),(q*.02,.08,-.05)],float),[(0,1,2,3)],fn,par=s.g,smooth=False);o.location=(q*.10,-.16,-.05);z=o.modifiers.new('t','SOLIDIFY');z.thickness=.01
    def at(s,t,loc,rz=0,pit=0.,roll=0.,wag=1.,sp=11.):
        s.g.location=loc;s.g.rotation_mode='YXZ' if 0 else 'XYZ';s.g.rotation_euler=(pit,roll,rz);s.g.scale=(s.sc,)*3;y=-.5+s.u;dx=wag*.085*np.sin(t*sp-s.u*4.)*s.u**1.6;X=dx[:,None]+s.r[:,None]*.62*np.cos(s.th);Y=np.repeat(y[:,None],len(s.th),1);Z=s.r[:,None]*np.sin(s.th);fs(s.o,np.stack([X,Y,Z],-1));s.o.data.shade_smooth();s.t.location=(dx[-1],.46,0);s.t.rotation_euler=(0,0,-wag*.55*math.cos(t*sp-4.2))
def basket(r=.30,h=.26,par=None):
    # woven basket: upright rods and rows passing over and under
    g=empty((0,0,0),par);m=[plain(c,.8,30,.4) for c in('#c99a5c','#b98749')];k=22;R=lambda z:r*(.80+.26*z/h)
    for j in range(k): a=j/k*6.2832;tube('rod',[(R(z)*math.cos(a),R(z)*math.sin(a),z) for z in(0,h*.5,h)],[.012,.012],m[1],g,0,0,na=8,n=10)
    for i in range(11):
        z=.012+(h-.02)*i/10;a=np.linspace(0,6.2832,k*4+1);q=.012*np.cos(a*k/2+3.1416*(i%2));tube('weave',np.stack([(R(z)+q)*np.cos(a),(R(z)+q)*np.sin(a),np.full(len(a),z)],1),[.0135,.0135],m[i%2],g,0,0,na=8,n=k*9)
    a=np.linspace(0,6.2832,50);tube('rim',np.stack([R(h)*np.cos(a),R(h)*np.sin(a),h+.008+.006*np.sin(a*24)],1),[.024,.024],m[1],g,0,0,na=10,n=160);cyl((0,0,0),(0,0,.02),r*.80,m[0],par=g);tube('hd',[(-R(h),0,h),(-r*.8,0,h+.22),(0,0,h+.34),(r*.8,0,h+.22),(R(h),0,h)],[.017,.017],m[1],g,.05,1,na=10,n=60);return g
def shore(dirx=0.,slope=.055,y0=2.,seed=4,hgt=.9,wob=.6):
    # beach falling into the sea towards +y
    def H(x,y):
        x=np.asarray(x,float);y=np.asarray(y,float);d=y-y0-dirx*x-wob*np.sin(x*.21+1.)-.35*noise2(x,y,5.,seed,2);return np.where(d<0,hgt*(1-np.exp(d*slope/hgt*1.7)),-d*slope*2.1)+.035*noise2(x,y,1.6,seed+1,3)*np.clip(1-d*.35,0,1)
    return H
def skyglow(elev=4,k=.42,sun=(-.4,8,1.6),col=(1,.60,.34),e=3.2): bg,sk=world(elev,230,k);Lt('SUN',tuple(q*10 for q in sun),(0,0,0),e,col,.04);return bg
def sunball(loc,r,col=(1,.60,.26),e=5.): o=ball(loc,r,emat(col,e),(1,1,1),None,4);o.visible_shadow=False;h_=Star((loc[0],loc[1]+2,loc[2]),r*6.5,(1,.55,.25),1.0);return h_
def clouds(n=7,y=240,z=(24,60),col='#fbe3d6',seed=4,a=.6,x=190):
    # soft far clouds: rows of overlapping puffs
    rn=random.Random(seed);D=Dust(n*7,col);P=[]
    for i in range(n):
        cx=rn.uniform(-x,x);cz=rn.uniform(*z);w=rn.uniform(14,30)
        for j in range(7): u=j/6-.5;P.append((cx+u*w*1.8,y+rn.uniform(-4,4),cz+rn.uniform(0,.22)*w*(1-4*u*u),w*(.62-.5*abs(u))*rn.uniform(.8,1.1),a*rn.uniform(.6,1)))
    def up(t,s=.5): [D.put(i,(p[0]+s*t,p[1],p[2]),p[3],p[4]) for i,p in enumerate(P)]
    return up
def ply(name,pts,mat,th,par=None):
    o=poly(name,np.array(pts,float),[tuple(range(len(pts)))],mat,par=par,smooth=False);q=o.modifiers.new('t','SOLIDIFY');q.thickness=th;q.offset=0;return o
# ---- people of this story
SAIL_=dict(tunic='#efe3cb',cloak='#5f8ea3',seed=61,s=1.06,hat='wrap',hatc='#d9c8a4',belt='#6b4527')
SON=dict(tunic='#f3e6cc',cloak='#c98a3a',seed=62,s=.96,hat='tail',hatc='#3f7f86',belt='#7a3f2a')
BOYA=dict(tunic='#f6ecd8',cloak='#b5583f',seed=63,s=.72,hat='cap',hatc='#3e5a72',hat2='#e2c27a',belt='#5a3a22');BOYB=dict(tunic='#f3e6cc',cloak='#5f8a4a',seed=64,s=.62,hat='tail',hatc='#e0a03c',belt='#7a4c2c')
def sailor(*a,**k): return Act(SAIL_,*a,**k)
def onboat(a,b): a.g.parent=b.g;return a

PALS=dict(dawn=((0,(.98,.52,.30)),(.07,(.80,.42,.36)),(.20,(.36,.29,.46)),(.45,(.10,.15,.36)),(1,(.03,.06,.20))),
 dusk=((0,(.82,.40,.28)),(.08,(.58,.31,.34)),(.22,(.24,.20,.38)),(.45,(.075,.11,.28)),(1,(.025,.045,.16))),
 night=((0,(.16,.12,.27)),(.10,(.10,.10,.26)),(.25,(.035,.055,.19)),(.5,(.012,.026,.11)),(1,(.006,.012,.055))),
 morn=((0,(1.,.72,.50)),(.08,(.92,.66,.56)),(.22,(.58,.60,.74)),(.5,(.26,.42,.70)),(1,(.12,.26,.56))))
def sky(a,b=None,k=1.,az=None,glow_=1.2):
    # gradient sky; with b a second one to fade into through the returned node; az: direction (degrees from +y) where the low sun warms the horizon
    w=bpy.data.worlds.new('w');S.world=w
    try:w.use_nodes=True
    except Exception:pass
    t=w.node_tree;L=t.links;bg=next(n for n in t.nodes if n.type=='BACKGROUND');bg.inputs[1].default_value=k;tc=N(t,'ShaderNodeTexCoord');sp=N(t,'ShaderNodeSeparateXYZ');L.new(tc.outputs['Generated'],sp.inputs[0]);o=[]
    for p in(a,b or a):
        r=N(t,'ShaderNodeValToRGB');e=r.color_ramp.elements;P=PALS[p];e[0].position=0;e[0].color=[*P[0][1],1];e[1].position=1;e[1].color=[*P[-1][1],1]
        for q,c in P[1:-1]: x=e.new(q);x.color=[*c,1]
        L.new(sp.outputs[2],r.inputs[0]);o.append(r.outputs[0])
    mx=N(t,'ShaderNodeMix',data_type='RGBA');mx.inputs[0].default_value=0;L.new(o[0],mx.inputs[6]);L.new(o[1],mx.inputs[7]);out=mx.outputs[2]
    if az is not None:
        d=N(t,'ShaderNodeVectorMath',operation='DOT_PRODUCT');L.new(tc.outputs['Generated'],d.inputs[0]);q=math.radians(az);d.inputs[1].default_value=(math.sin(q),math.cos(q),.03);m=N(t,'ShaderNodeMapRange',interpolation_type='SMOOTHERSTEP');m.inputs[1].default_value=.25;m.inputs[2].default_value=1.05;L.new(d.outputs['Value'],m.inputs[0]);pw=N(t,'ShaderNodeMath',operation='POWER');pw.inputs[1].default_value=2.;L.new(m.outputs[0],pw.inputs[0]);v=N(t,'ShaderNodeVectorMath',operation='MULTIPLY_ADD');cx=N(t,'ShaderNodeCombineXYZ');[L.new(pw.outputs[0],cx.inputs[i]) for i in range(3)];L.new(cx.outputs[0],v.inputs[0]);v.inputs[1].default_value=(.95*glow_,.42*glow_,.12*glow_);L.new(out,v.inputs[2]);out=v.outputs[0]
    L.new(out,bg.inputs[0]);return bg,mx.inputs[0]
def hzc(a,k=1.): c=PALS[a][0][1];return dict(haze=c,he=k*.95)
def hzall(col,e):
    for q in HZ: q.inputs[0].default_value=[*col,1];q.inputs[1].default_value=e
GOLD=(1,.80,.46);GREEN=(.42,1.,.72)
def mus(loc,r=.80,k=70,e=1.15): return Nur(loc,r,GOLD,e,k)
def khi(loc,r=.80,k=70,e=1.05): return Nur(loc,r,GREEN,e,k)
class Sway:
    # tufts of tall grass bending in the wind
    def __init__(s,n,area,H=lambda x,y:0,avoid=None,seed=5,h=.55,col='#7f9a4a',sc=(.8,1.4)):
        r=random.Random(seed);m=smat(col,.8,9,.1,.01);B=[];s.o=[]
        for k in range(4):
            V=[];F=[]
            for j in range(34):
                a=r.uniform(0,6.28);x,y=r.gauss(0,.07),r.gauss(0,.07);l=h*r.uniform(.5,1.1);b=r.uniform(.12,.42);dx,dy=math.cos(a)*l*b,math.sin(a)*l*b;px,py=-math.sin(a),math.cos(a);i=len(V)
                for q in range(6): u=q/5;w=.011*(1-u)**.7;c=(x+dx*u**1.8,y+dy*u**1.8,l*(u-.18*u*u));V+=[(c[0]-px*w,c[1]-py*w,c[2]),(c[0]+px*w,c[1]+py*w,c[2])]
                F+=[(i+2*q,i+2*q+1,i+2*q+3,i+2*q+2) for q in range(5)]
            o=poly('tuft',np.array(V),F,m);o.location=(0,0,-50);B.append(o)
        while n>0:
            n-=1;x=r.uniform(area[0],area[1]);y=r.uniform(area[2],area[3])
            if avoid and avoid(x,y): continue
            o=inst(B[n%4],(x,y,float(H(x,y))-.01),r.uniform(0,6.3),r.uniform(*sc));o.rotation_mode='XYZ';s.o.append((o,r.uniform(0,6.3),o.rotation_euler[2]))
    def at(s,t,w=1.):
        for o,p,z in s.o:
            x,y=o.location.x,o.location.y;q=(.16+.12*math.sin(t*1.7-x*.7-y*.3)+.05*math.sin(t*4.1+p))*w;o.rotation_euler=Matrix.Rotation(q,3,'Y').to_4x4().__matmul__(Matrix.Rotation(z,4,'Z')).to_euler()
class Drops:
    def __init__(s,n,r=.02,col='#cfe9ee'): m=plain(col,.05,4,.0);b=ball((0,0,-90),1.,m,(1,1,1),None,2);s.o=[inst(b,(0,0,-90),0,r) for _ in range(n)]
    def put(s,i,p,r=.02): s.o[i].location=p if p is not None else (0,0,-90);s.o[i].scale=(r,r,r*1.2)
def splash(D,t,t0,c,seed=1,v=1.,z0=0.,n=None):
    r=random.Random(seed);d=t-t0
    for i in range(n or len(D.o)):
        a=r.uniform(0,6.28);u=r.uniform(.15,.75)*v;w=r.uniform(.8,2.1)*v;q=r.uniform(.010,.024);z=c[2]+w*d-4.9*d*d
        D.put(i,(c[0]+math.cos(a)*u*d,c[1]+math.sin(a)*u*d,z) if 0<d and z>z0-.03 else None,q)
def ripple(c,t0,a=.05,v=.75,dur=2.6):
    def f(t,X,Y,Z,fo):
        d=t-t0
        if d<=0 or d>dur: return Z,fo
        R=np.hypot(X-c[0],Y-c[1]);k=a*(1-d/dur)*np.minimum(1,d/.12);w=np.exp(-((R-v*d*.7)/(.10+.20*d))**2);return Z+k*w*np.cos((R-v*d)*22/(1+.6*d)),np.maximum(fo,.5*np.exp(-((R-v*d*.5)/.10)**2)*max(0,1-d/.7))
    return f
class Wall:
    # dry-stone wall that can lean over its foot and loosen; k 0 leaning .. 1 straight and tight
    def __init__(s,x0,x1,h=2.1,y=0.,lean=.34,seed=3,rh=.27,th=.42,z=0.,mats=None):
        s.g=empty((0,y,z));ms=mats or [smat(c,.95,2.2,.7,.04,.22) for c in('#9d8a70','#ab987c','#8d7b64','#b8a486')];r=random.Random(seed);s.S=[];n=int(h/rh);s.lean=lean;s.n=n;s.x0,s.x1=x0,x1
        for k in range(n):
            x=x0
            while x<x1-.03:
                w=min(r.uniform(.30,.68),x1-x);w=x1-x if x1-x-w<.18 else w;o=boxm((0,0,0),(w-.018,th*r.uniform(.92,1.06),rh-.018),ms[r.randrange(4)],.052);o.parent=s.g;q=(k+1)/n
                s.S.append((o,Vector((x+w/2,r.uniform(-.015,.015),k*rh+rh/2)),Vector((r.uniform(-.10,.10)*q,-r.uniform(0,.20)*q*q,r.uniform(.0,.03))),(r.uniform(-.16,.16)*q,r.uniform(-.16,.16)*q,r.uniform(-.22,.22)*q),k,r.random()));x+=w
    def at(s,t,k):
        # k: global progress 0..1, the lower rows settle first
        for o,p,d,a,r,u in s.S:
            q=sm(0,1,min(1,max(0,k*1.7-.7*(r+u)/s.n)));e=1-q;th=s.lean*(1-sm(0,1,k))*(.55+.45*r/s.n);v=p+d*e;c,n=math.cos(th),math.sin(th);lift=.05*math.sin(q*3.1416);o.location=(v.x,v.y*c-v.z*n,v.y*n+v.z*c+lift);o.rotation_euler=(th+a[0]*e,a[1]*e,a[2]*e)
def cradle(loc,rz=0):
    # small wooden rocking cradle with a folded blanket, empty
    g=empty(loc);g.rotation_euler=(0,0,rz);wd=plain('#7a4f2c',.65,9,.55);w2=plain('#94643a',.65,9,.5);b=empty((0,0,0),g)
    for y in(-.52,.52):
        v,f=iso(lambda P:smax(smax(ell(P,(0,0,.42),(.40,9,.44)),np.abs(P[...,1])-.022,.01),-(P[...,2]-.10),.02),(-.5,-.08,-.1),(.5,.08,.95),70);o=poly('end',v,f,wd,par=b);o.location=(0,y,0)
        tube('rock',[(-.44,y,.10),(-.22,y,.025),(0,y,.0),(.22,y,.025),(.44,y,.10)],[.030,.036,.030],wd,b,0,0,na=12,n=40)
    for q in(-1,1):
        for i in range(4): a=(.42,.72,1.02,1.30)[i];o=boxm((q*.40*math.sin(a),0,.48-.40*math.cos(a)),(.020,1.02,.125),w2,.008);o.rotation_euler=(0,q*(1.5708-a),0);o.parent=b
    o=boxm((0,0,.12),(.44,1.0,.03),w2,.01);o.parent=b;v,f=iso(lambda P:ell(P,(0,0,0),(.27,.46,.085))+.018*noise3(P,.2,3,2),(-.4,-.6,-.2),(.4,.6,.2),60);o=poly('mat',v,f,cloth('#f2e8d4',1.4),par=b);o.location=(0,0,.20)
    v,f=iso(lambda P:np.maximum(np.abs(P[...,0])/.25,np.abs(P[...,1])/.20)**5+(np.abs(P[...,2])/.05)**2.2-1+.10*noise3(P,.16,4,2),(-.35,-.3,-.1),(.35,.3,.1),56);o=poly('bl',v,f,cloth('#8fb3a6',1.7),par=b);o.location=(0,-.22,.31);v,f=iso(lambda P:ell(P,(0,0,0),(.19,.12,.07))+.010*noise3(P,.12,3,2),(-.3,-.2,-.12),(.3,.2,.12),44);o=poly('pil',v,f,cloth('#fbf3e2',1.6),par=b);o.location=(0,.32,.29)
    return g,b
def toycart(loc,rz=0):
    # child's wooden pull-along cart with a string
    g=empty(loc);g.rotation_euler=(0,0,rz);wd=plain('#a5683a',.6,12,.5);rd_=plain('#b5452f',.55,16,.3);bl=plain('#3f7f86',.55,16,.3);boxm((0,0,.105),(.17,.30,.03),wd,.008).parent=g
    for q in(-1,1): boxm((q*.078,0,.15),(.016,.30,.075),rd_,.006).parent=g;boxm((0,q*.142,.15),(.17,.016,.075),rd_,.006).parent=g
    for x in(-1,1):
        for y in(-1,1): cyl((x*.095,y*.10,.062),(x*.122,y*.10,.062),.060,bl,n=30,par=g);cyl((x*.118,y*.10,.062),(x*.128,y*.10,.062),.016,wd,n=16,par=g)
    for i,(c,p) in enumerate((('#e0a03c',(-.02,-.05)),('#7f9a6a',(.03,.06)))): o=ball((p[0],p[1],.165),.048,plain(c,.5,20,.2),(1,1,1),g,3)
    tube('str',[(0,-.15,.11),(.03,-.26,.03),(-.05,-.40,.014),(.06,-.50,.014),(-.02,-.62,.014)],[.007,.007],ROPE(),g,0,0,na=8,n=60);return g
def talk(t,a,b,sp=8.5): return ges(t,a,b,.15,.15)*(.18+.42*abs(S5((t-a)*sp*.5))*(.6+.4*S5((t-a)*2.3)))
def vo(sh,t,w,a,b): return voice(sh,t,w) if f'{sh}{w}' in _env else talk(t,a,b)
BUCK=np.array([.27,-.13,.86,.165,-.33,.86,-.3,-.7,.1,-1,0,.0],float)
def hold2(h,y=-.33,w=.165):
    # both hands flat on the sides of something round held in front
    r=np.array([.275,-.10,(h+.86)/2+.0,w,y,h,.15,-1,.05,1,0,0],float);l=r.copy();l[6]*=-1;l[9]*=-1;return r,l
def hull_patch(B):
    # new light plank nailed over the hole
    m=plain('#d0a468',.7,9,.5);nl=plain('#4a4648',.45,20,.3);u=np.linspace(-.19,.19,14);v=np.linspace(1.9/7,3.15/7,5);P=np.stack([B.sec(u,np.full(14,x),off=.034) for x in v],1);ix=np.arange(70).reshape(14,5);o=poly('patch',P.reshape(-1,3),np.stack([ix[:-1,:-1],ix[1:,:-1],ix[1:,1:],ix[:-1,1:]],-1).reshape(-1,4),m,par=B.g);q=o.modifiers.new('t','SOLIDIFY');q.thickness=.03;q.offset=0
    for a in(1,12):
        for b in(1,3): ball(tuple(B.sec(np.array([u[a]]),np.array([v[b]]),off=.052)[0]),.014,nl,(1,1,1),B.g,2)
