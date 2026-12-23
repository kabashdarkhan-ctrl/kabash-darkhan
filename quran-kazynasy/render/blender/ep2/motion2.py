# natural motion for everyone: planted feet, weight shifts, real steps for the ranks, a proper elephant gait. exec'd just before the shots of e2s.py
from mathutils import kdtree
TAU=6.283185
def sdist(t,v,a,D):
    # steady speed v, easing to a stop between a and a+D ; returns distance, speed ratio
    if t<=a: return v*t,1.
    u=min(t-a,D);return v*(a+u-u*u/(2*D)),1-u/D
def hop(t,t0,n,T=.46,h=.075):
    # n small jumps with a soft landing ; returns height, squash
    u=(t-t0)/T
    if u<0 or u>=n: return 0.,0.
    u%=1.
    return (0.,.045*math.sin(u/.28*3.1416)) if u<.28 else (4*h*((u-.28)/.72)*(1-(u-.28)/.72),0.)
def rpath(p,v,st=1.0): return Path(lambda t:(p[0]+v[0]*t,p[1]+v[1]*t),DUR+1,stride=st)
_at1=Act.at
def _at2(s,t,loc=None,rz=None,yaw=0,pit=0,roll=0,walk=None,lie=0.,turn=0.,R='rest',L=None,**k):
    run=k.pop('run',0.)
    if LOGGING[0] or lie>0: return _at1(s,t,loc,rz,yaw=yaw,pit=pit,roll=roll,walk=walk,lie=lie,turn=turn,R=R,L=L,**k)
    ph0=s.ph;pit+=.05*k.get('op',0.)
    if walk is None:
        # standing: the weight goes slowly from one leg to the other, the head stays level, the arms hang loosely
        w=math.tanh(1.7*math.sin(t*.62+ph0*1.3));br=math.sin(t*1.25+ph0);G=np.array([0,0,0,0,.013*br,.004*br]+[0]*6)
        if isinstance(R,str): R=pose(R,-1)+G
        if L is None and not s.bag: L='rest'
        if isinstance(L,str): L=pose(L,1)+G*np.array([1,1,1,1,-1,1]+[1]*6)
        _at0(s,t,loc,rz,yaw=yaw+.05*math.sin(t*.41+ph0*2),pit=pit,roll=roll-.034*w,R=R,L=L,side=k.pop('side',0.)+.024*w,**k);s.g.rotation_euler[2]+=.035*w;skirt(s,(0,0),(0,0))
        for i,f in enumerate(s.D['feet']): q=(-1,1)[i];f.location=(q*.108,-.13-.022*max(0,-q*w),.05);f.rotation_euler=(0,0,q*.20)
        return
    ph,st,wk=walk if isinstance(walk,tuple) else (t*walk/TAU,.45,1.);run*=wk
    ph+=ph0/TAU;d=.6-.2*run;amp=.5*st*d/s.s;F=[]
    for i in(0,1): p=(ph+.5*i)%1;y,z,r=foot(.6*p/d if p<d else .6+.4*(p-d)/(1-d),amp,wk);F.append((y,z*(1+.7*run),r*(1+.3*run)))
    c=math.cos(TAU*ph-.6*3.1416);tw=math.cos(TAU*ph);tl=math.cos(TAU*ph-.35);sty=.88+.24*((ph0*.37)%1)
    a=.44*tw*wk*sty*(1+.35*run);b=.24+1.05*run;Rr=swing(-1,-a+.05,b+.30*max(0,-tl)*wk);Lr=swing(1,a+.05,b+.30*max(0,tl)*wk)
    if isinstance(R,str) and R=='rest': R=Rr
    if L is None and not s.bag or isinstance(L,str) and L=='rest': L=Lr
    _at0(s,t,loc,rz,yaw=yaw+.11*tw*wk,pit=pit+.020*math.cos(2*TAU*ph-.5)*wk-.03*wk-.10*run,roll=roll+.030*c*wk,R=R,L=L,lean=k.pop('lean',0.)+.045*wk+.13*run,side=k.pop('side',0.)-.028*c*wk,sway=.4,**k)
    g=s.g;z_=g.rotation_euler[2];sx=-.022*c*wk*s.s;g.location.x+=math.cos(z_)*sx;g.location.y+=math.sin(z_)*sx
    g.location.z+=((.017*math.cos(2*TAU*(ph-.30))-.010)*(1-run)+(.034*math.cos(2*TAU*(ph-.45))+.012)*run)*wk*s.s;g.rotation_euler[2]=z_-.090*tw*wk
    for i,f in enumerate(s.D['feet']): y,z,r=F[i];f.location=((-1,1)[i]*.092,-.10+y,.05+z);f.rotation_euler=(r,0,(-1,1)[i]*.07)
    skirt(s,[f[0] for f in F],[f[1] for f in F],.020*math.sin(TAU*ph-.9)*wk)
Act.at=_at2
def _gat(s,t,*a,**k):
    # the staff is set down with the opposite foot and stays there while the body passes it; a spear is carried just above the ground
    w=k.get('walk');Act.at(s,t,*a,**k)
    if LOGGING[0]: return
    dy=lz=th=0.
    if isinstance(w,tuple):
        y,z,_=foot(w[0]+s.ph/TAU+.5,.30*w[1]/s.s,w[2])
        if s.top<.5: dy=.42*y;lz=.8*z;th=math.asin(max(-.5,min(.5,(y-dy)/.8)))
        else: dy=.22*y;lz=.045*w[2];th=.10*y
    P=SPOSE.copy();P[1]+=.5*dy;P[4]+=dy;P[5]+=lz;arm(s.D,0,P[:3],P[3:6],P[6:9],P[9:12]);s.cache[0]=None;s.f.location=(-.262,-.330+dy,.80+lz);s.k.rotation_euler=(th,0,0)
Grand.at=_gat
# ---------- the ranks: the same light soldier in many real poses (12 steps of a walk, standing, covering the head)
class Base:
    def __init__(s,i):
        s.a=soldier(i,(0,0,-60),hold=1);s.M={};s.a.ph=0.
        s.pose_(('stand',0,0));s.items=[];V=[];F=[];MI=[];s.ms=[];off=0;dg=bpy.context.evaluated_depsgraph_get()
        for key,o in s.objs():
            e=o.evaluated_get(dg);m2=bpy.data.meshes.new_from_object(e,depsgraph=dg);n=len(m2.vertices)
            if not n or not len(m2.polygons): continue
            T=s.mat(o);full=s.co(m2)@T[:3,:3].T+T[:3,3];t=bpy.data.objects.new('t',m2);BC.objects.link(t)
            if n>700: q=t.modifiers.new('d','DECIMATE');q.ratio=max(.10,min(1.,300/n))
            bpy.context.view_layer.update();d2=bpy.context.evaluated_depsgraph_get();m3=bpy.data.meshes.new_from_object(t.evaluated_get(d2),depsgraph=d2);v=s.co(m3)@T[:3,:3].T+T[:3,3]
            kd=kdtree.KDTree(n);[kd.insert(p,j) for j,p in enumerate(full)];kd.balance();ix=np.array([kd.find(p)[1] for p in v])
            mt=o.data.materials[0] if len(o.data.materials) else None
            if mt not in s.ms: s.ms.append(mt)
            F+=[tuple(off+j for j in p.vertices) for p in m3.polygons];MI+=[s.ms.index(mt)]*len(m3.polygons);off+=len(v);s.items.append((key,n,ix,v-full[ix]));V.append(v);bpy.data.objects.remove(t);dg=bpy.context.evaluated_depsgraph_get()
        s.F,s.MI=F,MI;s.keep=[o for _,o in s.objs()];s.M[('stand',0,0)]=me=s.mesh(np.concatenate(V));o=bpy.data.objects.new('lite',me);BC.objects.link(o);o.location=(0,0,-60);s.D=dict(g=o);print('lite',len(me.vertices));s.hide()
    def hide(s):
        for c in s.a.g.children_recursive: c['h0']=c.get('h0',int(c.hide_render));c.hide_render=True
    def objs(s):
        A={o.name:('arm',i,j) for i in(0,1) for j,o in enumerate(s.a.D['arm'][i])}
        for o in s.a.g.children_recursive:
            if o.type=='MESH' and not o.name.startswith(('tongue','lap')) and not (o.get('h0',int(o.hide_render)) if o.name not in A else 0): yield A.get(o.name,o.name),o
    def mat(s,o): return np.array(Matrix.Translation((0,0,60))@o.matrix_world)
    def co(s,m): v=np.empty(len(m.vertices)*3,'f4');m.vertices.foreach_get('co',v);return v.reshape(-1,3).astype(float)
    def mesh(s,V): me=bpy.data.meshes.new('lite');me.from_pydata(V.tolist(),[],s.F);[me.materials.append(m) for m in s.ms];me.polygons.foreach_set('material_index',s.MI);me.shade_smooth();return me
    def pose_(s,key):
        a=s.a;a.cache=[None,None];kind,i,q=key;l=(0,0,-60)
        if kind=='walk': a.at(.5,l,0,walk=(i/12,.78,q/4))
        elif kind=='cover': k=q/4;up=pose('rest',1)*(1-k)+(pose('raise',1)+np.array([0,0,.02,-.12,0,.12]+[0]*6))*k;a.at(.5+i,l,(-.2,.2)[i]*k,L=up,pit=.20*k,lean=.16*k,roll=(.08,-.08)[i]*k,sq=.05*k,smile=-.5)
        else: a.at(.5+2.3*i,l,0)
        bpy.context.view_layer.update()
    def get(s,key):
        if A[1]=='steps': key=('stand',0,0)
        if key not in s.M:
            s.pose_(key);dg=bpy.context.evaluated_depsgraph_get();O=dict(s.objs());V=[]
            for k,n,ix,off in s.items:
                e=O[k].evaluated_get(dg);m=e.to_mesh();v=s.co(m);assert len(v)==n,(k,n,len(v));T=s.mat(O[k]);V.append((v@T[:3,:3].T+T[:3,3])[ix]+off);e.to_mesh_clear()
            s.M[key]=s.mesh(np.concatenate(V));s.hide()
        return s.M[key]
def base_soldiers(n=3): return [Base(i) for i in range(n)]
def _rinit(s,base,xs,ys,rz=0,seed=5,skip=lambda x,y:False):
    r=random.Random(seed);s.c=[]
    for y in ys:
        for x in xs:
            if skip(x,y): continue
            b=base[r.randrange(len(base))];g=crowd(b.D,(x+r.uniform(-.12,.12),y+r.uniform(-.12,.12),0),rz+r.uniform(-.06,.06),r.uniform(.96,1.08));s.c.append((g,tuple(g.location),r.uniform(0,.9),tuple(g.rotation_euler),b))
def _rat(s,t,d=(0,0),walk=None,cover=None,**_):
    # walk=(cycles, amount): everybody in step, each a hair early or late
    for g,l,p,e,b in s.c:
        k=cover(p) if cover else 0;q=int(round(4*k));ry=0;z=e[2]
        if q: me=b.get(('cover',int(p*7)%2,q));z+=.10*math.sin(t*3.1+p*9)*k;ry=.035*math.sin(t*5+p*20)*k
        elif walk and round(walk[1]*4)>=1: me=b.get(('walk',int(((walk[0]+.07*(p-.45))%1)*12+.5)%12,int(round(walk[1]*4))))
        else: me=b.get(('stand',int(p*20)%3,0));ry=.016*math.sin(t*.7+p*9);z+=.05*math.sin(t*.45+p*13)
        if g.data!=me: g.data=me
        g.location=(l[0]+d[0],l[1]+d[1],l[2]);g.rotation_euler=(0,ry,z)
Ranks.__init__=_rinit;Ranks.at=_rat
# ---------- the elephant
def _eat(s,t,loc,rz=0,walk=None,kneel=0.,yaw=0.,pit=0.,curl=.15,side=0.,bl=None):
    # walk=(cycles, stride, amount): four-beat walk (hind, fore, other hind, other fore), 70% of the time each foot stands still on the ground
    ph,st,wk=walk or (0.,1.,0.);kf=sm(0,.80,kneel);kb=sm(.22,1,kneel);zf=.70*kf;zb=.70*kb;th=math.asin((zf-zb)/1.35);sw=math.sin(TAU*ph)*wk;c2=math.cos(2*TAU*ph)*wk;idle=(1-wk)*(1-kneel)*math.sin(t*.55)
    s.g.location=(loc[0],loc[1],loc[2]-(zf-.5*math.sin(th))*s.sc);s.g.rotation_euler=(th,0,rz);s.g.scale=(s.sc,)*3
    for i,(l,l2,x,y) in enumerate(s.legs):
        p=kf if i<2 else kb;z_=zf if i<2 else zb;al=(1.10 if i<2 else .98)*min(1,p*1.25);H=1.18-z_;lo,hi=0.,1.62
        for _ in range(26):
            be=(lo+hi)/2
            if .56*math.cos(al)+.61*math.cos(be)+.225*math.sin(be)>H: lo=be
            else: hi=be
        be=be if p>.001 else 0.;a=0.;b=0.
        if wk:
            q=(ph-(.25,.75,0.,.5)[i])%1;A_=min(.50,.35*st/s.sc)
            if q<.70: f=-A_+2*A_*q/.70;k=0.
            else: u=(q-.70)/.30;f=A_-2*A_*u*u*(3-2*u);k=math.sin(u*3.1416)**1.3*min(1.,.45+st/1.6)
            a=(math.asin(f/1.17)-(.52 if i<2 else .42)*k)*wk;b=(1.02 if i<2 else .80)*k*wk
        l.rotation_euler=(-al-th+a,0,0);l2.rotation_euler=(al+be+b,0,0);l.location=(x*(1+(.16 if i<2 else .42)*p),y+(.0 if i<2 else .10)*p,1.18)
    s.b.location=(.020*sw+.018*idle,0,.016*c2);s.b.rotation_euler=(.006*c2,.020*sw+.010*idle,.018*math.cos(TAU*ph)*wk);s.b.scale=(1,1,1+.010*math.sin(t*1.5))
    s.h.location=(.030*sw+.02*idle,-1.05,1.98+.02*math.sin(t*1.5)+.020*c2);s.h.rotation_euler=(pit-.85*th+.025*math.sin(t*1.1)*(1-wk)+.045*math.cos(2*TAU*ph+.8)*wk,.022*math.sin(t*.8)-.025*sw,yaw+.03*math.sin(TAU*ph-.6)*wk)
    s.tl.rotation_euler=(.08*math.sin(t*.9),0,.20*math.sin(t*1.5)+.22*math.sin(TAU*ph-1.)*wk)
    for q,e in zip((-1,1),s.ears): f=math.sin(t*1.7+q*.35);e.rotation_euler=(0,.03*f,q*(.42+.20*f+.05*math.sin(t*3.4+q)))
    b=(1-max(0,1-abs(((t+.7)%3.7)-.1)/.1)) if bl is None else bl
    for e in s.e: e.scale=(.80,.42,1.15*max(b,.08))
    M=Matrix.LocRotScale(s.g.location,s.g.rotation_euler,s.g.scale)@Matrix.LocRotScale(s.h.location,s.h.rotation_euler,None);r2=np.array(M)[2];co_=np.empty(s.n*s.k*3,'f4')
    for _ in range(24):
        # the trunk never goes into the ground: it curls up as the head comes down
        s.trunk(t,curl,side+.16*math.sin(TAU*ph-1.2)*wk);s.tr.data.vertices.foreach_get('co',co_)
        if (co_.reshape(-1,3)@r2[:3]+r2[3]).min()>.05: break
        curl+=.07
Elephant.at=_eat
def elog(el,t,walk):
    if LOGGING[0]: ELS.append((t,(walk[0]*TAU if walk and walk[2]>.12 else None),tuple(el.g.location)))
