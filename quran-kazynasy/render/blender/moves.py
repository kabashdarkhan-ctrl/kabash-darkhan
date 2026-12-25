# human walking, side-sleeping under a blanket, dog gait and a movement log for the foley; exec'd at the end of nur_lib.py
LOG=[];LOGGING=[False]
class Path:
    # a walk along fn(t)->(x,y): heading follows the path, steps follow the distance covered
    def __init__(s,fn,T=20.,stride=None,rz0=None):
        s.t=np.arange(0,T,.02);P=np.array([fn(q) for q in s.t],float);d=np.hypot(*np.diff(P,axis=0).T);s.P=P;s.d=np.insert(np.cumsum(d),0,0)
        k=np.ones(15)/15;v=np.gradient(s.d,.02);s.v=np.convolve(np.pad(v,7,'edge'),k,'valid');m=10;q=np.pad(P,((m,m),(0,0)),'edge');D=q[2*m:]-q[:-2*m]
        h=np.arctan2(D[:,0],-D[:,1]);ok=np.hypot(*D.T)>.012;idx=np.where(ok,np.arange(len(h)),-1);idx=np.maximum.accumulate(idx);idx[idx<0]=np.argmax(ok);h=np.unwrap(h[idx]);s.h=np.convolve(np.pad(h,12,'edge'),np.ones(25)/25,'valid')
        vm=np.percentile(s.v[s.v>.05],70);s.vm=vm;s.stride=stride or .27+.62*vm
    def __call__(s,t):
        f=lambda a:float(np.interp(t,s.t,a));return (f(s.P[:,0]),f(s.P[:,1])),f(s.h),(f(s.d)/s.stride,s.stride,min(1.,f(s.v)/(.55*s.vm)))
def foot(p,amp,wk):
    # p: 0 heel strike .. .6 toe off .. 1 ; returns y offset, height, pitch
    p=p%1.
    if p<.6: y=-amp+2*amp*p/.6;z=0.;r=-.38*(1-sm(0,.11,p))+.55*sm(.40,.60,p);z=.055*sm(.42,.60,p)
    else: q=(p-.6)/.4;e=q*q*(3-2*q);y=amp-2*amp*e;z=.055*(1-e)+.050*math.sin(q*3.1416);r=.55*(1-sm(0,.5,q))-.38*sm(.45,1,q)
    return y*wk,z*wk,r*wk
def swing(q,a,bend):
    # arm hanging from the shoulder, swung by angle a (forward > 0), elbow bent
    ex,ey,ez=.232,-.185*math.sin(a),.965-.185*math.cos(a);b=a+bend;return np.array([ex,ey,ez,.232-.03*bend,ey-.215*math.sin(b),ez-.215*math.cos(b),-q*.10,-math.sin(b+.25),-math.cos(b+.25),-q,-.25,0],float)
def skirt(A,fy,fz,lagx=0.,tuck=0.):
    # legs push the hem of the robe; tuck pulls it in when lying
    if not hasattr(A,'cl'):
        A.cl=[]
        for o in A.g.children:
            if o.name.startswith(('tunic','cloak')):
                v=np.empty(len(o.data.vertices)*3,'f4');o.data.vertices.foreach_get('co',v);A.cl.append((o,v.reshape(-1,3).copy()))
        A.moved=False
    if not A.moved and tuck==0 and not any(fy) and not any(fz): return
    A.moved=bool(tuck or any(fy) or any(fz))
    for o,V in A.cl:
        W=V.copy();x,y,z=V.T;low=np.clip((.70-z)/.64,0,1);lw=low**1.15;s_=np.clip(.5+x/.26,0,1);s_=s_*s_*(3-2*s_)
        for i,w in((0,1-s_),(1,s_)):
            f=fy[i];front=np.clip(.5-y/.22,0,1);side=front if f<0 else 1-front;W[:,1]+=lw*w*f*(.22+.70*side);W[:,2]+=lw**2*w*fz[i]*.45*front
        W[:,0]+=lw*lagx
        if tuck: k=1-tuck*.86*np.clip((.86-z)/.34,0,1);W[:,0]*=k;W[:,1]*=k
        o.data.vertices.foreach_set('co',W.ravel());o.data.update()
_at0=Act.at
def _at(s,t,loc=None,rz=None,yaw=0,pit=0,roll=0,walk=None,lie=0.,turn=0.,R='rest',L=None,**k):
    s.cur=t
    if LOGGING[0]:
        f=lambda v,q:pose(v,q) if isinstance(v,str) else np.array(v,float)
        w=None if walk is None else (walk if isinstance(walk,tuple) else (t*walk/6.2832,.45,1.))
        LOG.append((t,id(s),'man',None if w is None else (w[0]+s.ph/6.2832,w[2]),tuple(loc or s.loc)[:3],np.concatenate([f(R,-1)[3:6],f('bag' if L is None and s.bag else 'rest' if L is None else L,1)[3:6]]),lie));return
    if lie>0:
        # lying: turn about the hips so that sitting up looks human; turn -1..1 rolls onto a side
        _at0(s,t,loc,rz,yaw=yaw,pit=pit,roll=roll,lie=0.,R=R,L=L,**dict(k,sway=k.get('sway',1.)*(1-lie)))
        l=Vector(loc or s.loc);rz=s.rz if rz is None else rz;S_=s.s;hz=.55*S_;hip=l+Vector((0,0,.15*S_*(1-lie)+(.235+.03*abs(turn))*S_*lie));rx=-1.44*lie
        M=Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(rx,4,'X')@Matrix.Rotation(turn*1.12*lie,4,'Z');s.g.rotation_euler=M.to_euler();s.g.location=hip-(M@Vector((0,0,hz)));s.g.scale=(S_,)*3
        for i,f in enumerate(s.D['feet']): f.location=((-1,1)[i]*.05,0,.62)
        if s.lap: q=max(1-lie*1.6,.001);s.lap.scale=(q,)*3
        skirt(s,(0,0),(0,0),0,sm(0,.5,lie))
        for c in s.g.children:
            if c.name.startswith('belt'): c.hide_render=lie>.3
            if c.name.startswith(('bag','strap')): c.hide_render=lie>.7
        return
    if walk is None:
        _at0(s,t,loc,rz,yaw=yaw,pit=pit,roll=roll,R=R,L=L,**k);skirt(s,(0,0),(0,0))
        for i,f in enumerate(s.D['feet']): f.location=((-1,1)[i]*.105,-.13,.05);f.rotation_euler=(0,0,0)
        return
    ph,st,wk=walk if isinstance(walk,tuple) else (t*walk/6.2832,.45,1.)
    ph+=s.ph/6.2832;amp=.30*st/s.s;F=[foot(ph+(.5 if i else 0),amp,wk) for i in(0,1)];c=math.cos(6.2832*ph-.6*3.1416);tw=math.cos(6.2832*ph)
    # c>0: right foot (index 0) carries the weight
    a=.42*tw*wk;Rr=swing(-1,-a+.04,.22+.22*max(0,-tw)*wk);Lr=swing(1,a+.04,.22+.22*max(0,tw)*wk)
    if R=='rest': R=Rr
    if L is None and not s.bag or L=='rest': L=Lr
    _at0(s,t,loc,rz,yaw=yaw+.10*tw*wk,pit=pit+.022*math.cos(12.566*ph)*wk-.03*wk,roll=roll+.030*c*wk,R=R,L=L,lean=k.pop('lean',0.)+.045*wk,side=k.pop('side',0.)-.026*c*wk,sway=.4,**k)
    g=s.g;rz_=g.rotation_euler[2];sx=-.020*c*wk*s.s;g.location.x+=math.cos(rz_)*sx;g.location.y+=math.sin(rz_)*sx;g.location.z+=(.016*math.cos(12.566*(ph-.30))-.010)*wk*s.s;g.rotation_euler[2]=rz_-.085*tw*wk
    for i,f in enumerate(s.D['feet']): y,z,r=F[i];f.location=((-1,1)[i]*.095,-.10+y,.05+z);f.rotation_euler=(r,0,0)
    skirt(s,[f[0] for f in F],[f[1] for f in F],.018*math.sin(6.2832*ph-.9)*wk)
Act.at=_at
_dog0=Dog.at
def _dat(s,t,loc,rz=0,yaw=0,pit=0,walk=None,sc=1.,bl=None,wag=1.):
    if LOGGING[0]: LOG.append((t,id(s),'dog',None if not walk else ((walk[0],walk[2]) if isinstance(walk,tuple) else (t*walk/6.2832,1.)),tuple(loc),None,0));return
    _dog0(s,t,loc,rz,yaw,pit,None,sc,bl,wag)
    if s.ly: return
    if not walk:
        for l in s.legs: l.rotation_euler=(0,0,0);l.location.z=.345
        return
    ph,st,wk=walk if isinstance(walk,tuple) else (t*walk/6.2832,.42,1.);A_=.30*st/sc
    for l,o in zip(s.legs,(.25,.75,0.,.5)):
        p=(ph+o)%1
        if p<.6: y=-A_+2*A_*p/.6;z=0.
        else: q=(p-.6)/.4;e=q*q*(3-2*q);y=A_-2*A_*e;z=.045*math.sin(q*3.1416)
        # legs are 0.34 long and hang from the hip; negative y is forward
        l.rotation_euler=(math.asin(max(-.8,min(.8,y*wk/.34))),0,0);l.location.z=.345+z*wk
    c2=math.cos(12.566*ph);s.g.location.z+=.007*c2*wk;s.g.rotation_euler[1]=.022*math.sin(6.2832*ph)*wk;s.g.rotation_euler[2]=rz+.035*math.cos(6.2832*ph)*wk;s.h.rotation_euler[0]+=.05*math.cos(12.566*ph+.7)*wk
Dog.at=_dat
class Blanket:
    # wool blanket draped over a sleeper; local frame: hips at 0, head towards +y
    def __init__(s,col,band,scale=1.,nx=96,ny=120):
        s.nx,s.ny,s.s=nx,ny,scale;s.U,s.V=np.meshgrid(np.linspace(-1,1,nx),np.linspace(0,1,ny),indexing='ij');ix=np.arange(nx*ny).reshape(nx,ny);F=np.stack([ix[:-1,:-1],ix[1:,:-1],ix[1:,1:],ix[:-1,1:]],-1).reshape(-1,4)
        s.g=empty();s.o=poly('blanket',np.zeros((nx*ny,3)),F,cloth(col,1.3),par=s.g);s.o.data.materials.append(cloth(band,1.3));vv=np.tile(np.arange(ny-1)/(ny-1),nx-1);mi=(((vv>.05)&(vv<.085))|((vv>.105)&(vv<.12))|((vv>.90)&(vv<.935))).astype('i4');s.o.data.polygons.foreach_set('material_index',mi);m=s.o.modifiers.new('t','SOLIDIFY');m.thickness=.022;m.offset=1
        s.n1=noise2(s.U*.7,s.V*1.7,.55,11,3);s.n2=noise2(s.U*.9+3,s.V*1.7,.22,12,2)
    def at(s,loc,rz,turn=0.,up=0.,breath=0.,w=.62,cover=0.):
        top=(.31+cover)*(1-up)+.12*up;X=s.U*w*(1+.05*np.sin(s.V*9))+.02*s.n1;Y=top+(-.86-top)*s.V+.05*s.n1*s.V+.03*np.sin(s.U*3+1)
        k=turn*.30*(1-up);H=lambda a:np.array(a,float);hp=H((0,0.));kn=[H((.10+k,-.30-.03*abs(turn)))*(1-up)+H((.33,-.19))*up,H((-.08+k*.75,-.31))*(1-up)+H((-.33,-.19))*up];an=[H((.09-k*.25,-.66+.14*abs(turn)))*(1-up)+H((.02,-.32))*up,H((-.08-k*.25,-.68+.14*abs(turn)))*(1-up)+H((-.02,-.32))*up]
        def bump(a,b,h0,h1,r):
            a=H(a);b=H(b);d=b-a;q=np.clip(((X-a[0])*d[0]+(Y-a[1])*d[1])/max(1e-6,d@d),0,1);D=np.hypot(X-a[0]-q*d[0],Y-a[1]-q*d[1]);return (h0+(h1-h0)*q)/(1+(D/r)**4.2)
        T=.45+.03*abs(turn)+.018*breath;L=[bump((0,.42),(0,.02),T*(1-up)+.30*up,(.46)*(1-up)+.32*up,.30)]
        for i in(0,1): h=(.33+.10*abs(turn)*(i==0))*(1-up)+.30*up;L+=[bump(hp,kn[i],.42*(1-up)+.30*up,h,.20),bump(kn[i],an[i],h,.22,.165)]
        L.append(bump((0,.0),(0,-.55),.42*(1-up)+.1*up,.24*(1-up)+.02*up,.20))
        Z=np.sum([l**6 for l in L],0)**(1/6);cov=np.clip(Z/.30,0,1);Z=np.maximum(Z-.012,0)+.016+(.026*np.abs(s.n1)+.020*np.abs(s.n2))*(.45+.55*cov)+.018*np.sin((X*1.2+Y*.8)*17+3*s.n1)*cov*(1-cov)*2.4
        P=np.stack([X,Y,Z],-1).reshape(-1,3)*s.s;s.o.data.vertices.foreach_set('co',P.astype('f4').ravel());s.o.data.update();s.o.data.shade_smooth();s.g.location=loc;s.g.rotation_euler=(0,0,rz)
def pillow(col):
    v,f=iso(lambda P:ell(P,(0,0,0),(1,.62,.42))+.05*noise3(P,.7,5,2),(-1.3,-1,-.8),(1.3,1,.8),46);o=poly('pillow',v,f,cloth(col,1.3));o.scale=(.33,)*3;return o
