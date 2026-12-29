import bpy,sys,math,numpy as np,random
from mathutils import Vector
from skimage.measure import marching_cubes
from scipy.spatial import cKDTree
rng=np.random.default_rng(4)
def smin(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
def smax(a,b,k): return -smin(-a,-b,k)
def ell(P,c,r):
    q=(P-np.array(c,'f4'))/np.array(r,'f4'); k0=np.linalg.norm(q,axis=-1); k1=np.linalg.norm(q/np.array(r,'f4'),axis=-1); return k0*(k0-1)/np.maximum(k1,1e-6)
def cap(P,a,b,ra,rb):
    a=np.array(a,'f4');b=np.array(b,'f4');ab=b-a;t=np.clip(((P-a)@ab)/(ab@ab),0,1);return np.linalg.norm(P-a-t[...,None]*ab,axis=-1)-(ra*(1-t)+rb*t)
def poly(name,v,f,mat,col=None,smooth=True,par=None):
    m=bpy.data.meshes.new(name);m.from_pydata(v.tolist() if hasattr(v,'tolist') else v,[],f.tolist() if hasattr(f,'tolist') else f)
    if smooth: m.shade_smooth()
    if col is not None:
        a=m.color_attributes.new('Col','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.concatenate([col,np.ones((len(col),1))],1).astype('f4').ravel())
    m.materials.append(mat);o=bpy.data.objects.new(name,m);bpy.context.collection.objects.link(o)
    if par:o.parent=par
    return o
def iso(fn,lo,hi,n):
    lo=np.array(lo,'f4');hi=np.array(hi,'f4');st=(hi-lo).max()/n;ax=[np.arange(lo[i],hi[i]+st,st,dtype='f4') for i in range(3)]
    G=np.stack(np.meshgrid(*ax,indexing='ij'),-1);d=fn(G);v,f,_,_=marching_cubes(d,0);return (v*st+lo).astype('f4'),f[:,::-1]
# ---------- materials
def nt(name):
    m=bpy.data.materials.new(name)
    try:m.use_nodes=True
    except Exception:pass
    t=m.node_tree;b=next(n for n in t.nodes if n.type=='BSDF_PRINCIPLED');return m,t,b
def lin(h): c=[int(h[i:i+2],16)/255 for i in(1,3,5)];return [x/12.92 if x<.04045 else ((x+.055)/1.055)**2.4 for x in c]
def N(t,ty,**k):
    n=t.nodes.new(ty)
    for a,b in k.items():
        if a[0]=='_': n.inputs[a[1:].replace('_',' ')].default_value=b
        else: setattr(n,a,b)
    return n
def noisebump(t,b,scale,strength,dist=.01,detail=6,coord='Object'):
    c=N(t,'ShaderNodeTexCoord');n=N(t,'ShaderNodeTexNoise',_Scale=scale,_Detail=detail);bp=N(t,'ShaderNodeBump',_Strength=strength,_Distance=dist)
    t.links.new(c.outputs[coord],n.inputs['Vector']);t.links.new(n.outputs[0],bp.inputs['Height']);t.links.new(bp.outputs[0],b.inputs['Normal']);return c,n,bp
def varcol(t,b,c,n,col,amt=.3):
    r=N(t,'ShaderNodeValToRGB');L=lin(col);r.color_ramp.elements[0].position=.3;r.color_ramp.elements[1].position=.72;r.color_ramp.elements[0].color=[x*(1-amt) for x in L]+[1];r.color_ramp.elements[1].color=[min(1,x*(1+amt)) for x in L]+[1]
    t.links.new(n.outputs[0],r.inputs[0]);t.links.new(r.outputs[0],b.inputs['Base Color']);return r
def skinmat():
    m,t,b=nt('skin');a=N(t,'ShaderNodeAttribute',attribute_name='Col');t.links.new(a.outputs['Color'],b.inputs['Base Color'])
    b.inputs['Roughness'].default_value=.56;b.inputs['Subsurface Weight'].default_value=.38;b.inputs['Subsurface Radius'].default_value=(1,.35,.18);b.inputs['Subsurface Scale'].default_value=.022
    b.inputs['Coat Weight'].default_value=.0;b.inputs['Coat Roughness'].default_value=.3;noisebump(t,b,260,.08,.002);return m
def cloth(col,sc=1.,felt=False):
    q=[int(int(col[i:i+2],16)*(.86 if col[1]<'c' else .97)) for i in(1,3,5)];col='#%02x%02x%02x'%tuple(q)
    m,t,b=nt('cloth');b.inputs['Roughness'].default_value=.88;b.inputs['Sheen Weight'].default_value=.12 if not felt else .7;b.inputs['Sheen Roughness'].default_value=.45
    c,n,bp=noisebump(t,b,9,.35,.012);varcol(t,b,c,n,col,.16)
    uv=N(t,'ShaderNodeTexCoord');w=[]
    for ax in('X','Y'):
        q=N(t,'ShaderNodeTexWave',bands_direction=ax,_Scale=95*sc,_Distortion=.6);t.links.new(uv.outputs['UV'],q.inputs['Vector']);w.append(q)
    mx=N(t,'ShaderNodeMath',operation='MULTIPLY');t.links.new(w[0].outputs[1],mx.inputs[0]);t.links.new(w[1].outputs[1],mx.inputs[1])
    b2=N(t,'ShaderNodeBump',_Strength=.0 if felt else .45,_Distance=.002);t.links.new(mx.outputs[0],b2.inputs['Height']);t.links.new(bp.outputs[0],b2.inputs['Normal']);t.links.new(b2.outputs[0],b.inputs['Normal']);return m
def hairmat(mel,red=.4,rough=.28):
    m,t,b=nt('hair');o=next(n for n in t.nodes if n.type=='OUTPUT_MATERIAL');h=t.nodes.new('ShaderNodeBsdfHairPrincipled');h.parametrization='MELANIN'
    for k,v in{'Melanin':mel,'Melanin Redness':red,'Roughness':.42,'Radial Roughness':.6,'Random Color':.25,'Random Roughness':.2}.items():
        if k in h.inputs:h.inputs[k].default_value=v
    t.links.new(h.outputs[0],o.inputs[0]);return m
def eyemat(col):
    m,t,b=nt('eye');c=N(t,'ShaderNodeTexCoord');s=N(t,'ShaderNodeSeparateXYZ');t.links.new(c.outputs['Object'],s.inputs[0])
    p=N(t,'ShaderNodeCombineXYZ');t.links.new(s.outputs[0],p.inputs[0]);t.links.new(s.outputs[2],p.inputs[1]);ln=N(t,'ShaderNodeVectorMath',operation='LENGTH');t.links.new(p.outputs[0],ln.inputs[0])
    r=N(t,'ShaderNodeValToRGB');e=r.color_ramp.elements;L=lin(col);white=(.78,.75,.72,1);stops=[(0,(.004,.003,.003,1)),(.25,(.004,.003,.003,1)),(.27,[x*.35 for x in L]+[1]),(.40,[min(1,x*1.5) for x in L]+[1]),(.5,[x*.9 for x in L]+[1]),(.545,(.02,.012,.01,1)),(.59,white),(1,(.8,.68,.64,1))]
    while len(e)<len(stops): e.new(.5)
    for q,(a,cc) in zip(e,stops): q.position=min(1,a*1.2);q.color=cc
    no=N(t,'ShaderNodeTexNoise',_Scale=9,_Detail=5);t.links.new(c.outputs['Object'],no.inputs['Vector']);ma=N(t,'ShaderNodeMath',operation='MULTIPLY_ADD');ma.inputs[1].default_value=.03;t.links.new(no.outputs[0],ma.inputs[0]);t.links.new(ln.outputs['Value'],ma.inputs[2]);t.links.new(ma.outputs[0],r.inputs[0]);t.links.new(r.outputs[0],b.inputs['Base Color'])
    b.inputs['Roughness'].default_value=.4;b.inputs['Coat Weight'].default_value=.06;b.inputs['Specular IOR Level'].default_value=.25;b.inputs['Coat Roughness'].default_value=.04;b.inputs['Subsurface Weight'].default_value=.05;b.inputs['Subsurface Scale'].default_value=.01;return m
def glint():
    m,t,b=nt('glint');b.inputs['Emission Color'].default_value=(1,1,1,1);b.inputs['Emission Strength'].default_value=1.0;return m
def plain(col,rough=.6,scale=20,bump=.3,amt=.25,dist=.01):
    m,t,b=nt('plain');c,n,bp=noisebump(t,b,scale,bump,dist);varcol(t,b,c,n,col,amt);b.inputs['Roughness'].default_value=rough;return m
# ---------- hair
def strands(name,P,rad,mat,par,loc=(0,0,0),sc=1.):
    n,k,_=P.shape;h=bpy.data.hair_curves.new(name);h.add_curves([k]*n);h.attributes['position'].data.foreach_set('vector',P.astype('f4').ravel())
    a=h.attributes.get('radius') or h.attributes.new('radius','FLOAT','POINT');t=np.linspace(0,1,k);a.data.foreach_set('value',np.tile(rad*(1-.75*t**1.5),n).astype('f4'))
    h.materials.append(mat);o=bpy.data.objects.new(name,h);bpy.context.collection.objects.link(o);o.parent=par;o.location=loc;o.scale=(sc,)*3;return o
def sample(v,f,w,n):
    t=v[f];cr=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);A=np.linalg.norm(cr,axis=1);p=A*w[f].mean(1);i=rng.choice(len(f),n,p=p/p.sum());u=rng.random((n,2));m=u.sum(1)>1;u[m]=1-u[m]
    q=t[i];nr=cr[i]/np.maximum(A[i],1e-9)[:,None];return q[:,0]+(q[:,1]-q[:,0])*u[:,:1]+(q[:,2]-q[:,0])*u[:,1:],nr
C=np.array([0,.06,.24]);CR=np.array([.87,.92,.86])
def grow(root,L,style,seg=9):
    n=len(root);d0=(root-C)/CR;d0/=np.linalg.norm(d0,axis=1)[:,None];crown=np.array([.12,.42,.9]);crown/=np.linalg.norm(crown)
    P=np.zeros((n,seg,3));P[:,0]=root;p=root.copy();tan=d0-(d0@crown)[:,None]*crown;tan/=np.maximum(np.linalg.norm(tan,axis=1),.15)[:,None]
    front=np.clip((-d0[:,1]-.2)*1.6,0,1)[:,None];side=np.array([[1.,-.25,0]]);top=np.clip((d0[:,2]-.45)/.4,0,1)[:,None];wv=np.stack([np.sin(root[:,1]*7+root[:,0]*4+style.get('ph',0)),np.cos(root[:,0]*8+style.get('ph',0)),np.zeros(n)],1);dr=d0*(.38+.5*top)+wv*top*.42+tan*.95*(1-.8*front)+side*front*style.get('part',.7)*1.25+crown*front*.62+rng.normal(0,style.get('rnd',.07),(n,3));lift=style.get('lift',.05)
    for s in range(1,seg):
        dr/=np.linalg.norm(dr,axis=1)[:,None];p=p+dr*(L/(seg-1))[:,None];q=(p-C)/CR;r=np.linalg.norm(q,axis=1);mn=1.03+(lift+(style.get('quiff',.13)*front[:,0]+.11*top[:,0]))*np.minimum(1,s/3.5)
        k=r<mn;p[k]=C+(q[k]/r[k][:,None])*CR*mn[k][:,None];P[:,s]=p;dr=dr+np.array([0,0,-.3])*style.get('grav',1)*(1-.45*front)+tan*.12
    return P
def clump(P,ng,amt,curl=0,cf=2.2):
    n,k,_=P.shape;g=rng.choice(n,ng,replace=False);_,i=cKDTree(P[g,0]).query(P[:,0]);G=P[g][i];t=np.linspace(0,1,k)[None,:,None];off=P-G;R=G+off*(1-amt*t**.8)
    if curl:
        ph=rng.uniform(0,6.28,ng)[i][:,None];a=np.linspace(0,1,k)[None]*6.28*cf+ph;am=curl*np.minimum(1,np.linspace(0,1,k)*3)[None];T=np.gradient(G,axis=1);T/=np.maximum(np.linalg.norm(T,axis=2,keepdims=True),1e-6);u=np.cross(T,[0,0,1.]);u/=np.maximum(np.linalg.norm(u,axis=2,keepdims=True),1e-6);w=np.cross(T,u);R=R+(u*np.cos(a)[...,None]+w*np.sin(a)[...,None])*am[...,None]
    return R
# ---------- head
def head(par,o,st):
    er=.262*st['eye'];ex=.325*(1+.45*(st['eye']-1));ey=-.63+.05*(st['eye']-1);ez=.02;jw=o.get('jaw',1);E=[np.array([s*ex,ey,ez]) for s in(-1,1)]
    def mz(x): return -.515+1.25*x*x*o.get('smile',1)
    def fn(P):
        x,y,z=P[...,0],P[...,1],P[...,2]
        d=ell(P,(0,.06,.24),(.86,.91,.85));d=smin(d,ell(P,(0,-.17,-.25),(.70*jw,.67,.58)),.22);d=smin(d,ell(P,(0,-.5,-.68),(.2*jw,.19,.14)),.22)
        ax=np.abs(x);Q=np.stack([ax,y,z],-1)
        d=smin(d,ell(Q,(.42,-.47,-.27),(.30,.29,.25)),.2);d=smin(d,cap(Q,(.14,-.76,.36),(.5,-.6,.36),.05,.04),.2)
        d=smin(d,cap(P,(0,-.76,.10),(0,-.95,-.17),.035,.082*o.get('nose',1)),.12);d=smin(d,ell(Q,(.07,-.88,-.195),(.055,.075,.048)),.05)
        d=smax(d,-ell(Q,(.05,-.955,-.262),(.026,.03,.02)),.02)
        ca,sa=.80,.60;ox,oy,oz=ax-.875,y-.07,z+.03;eu=ox*ca+oy*sa;ev=-ox*sa+oy*ca;tl=oz*.985+eu*.12;E3=np.stack([eu,ev,tl],-1)
        ear=smin(ell(E3,(.115,0,.055),(.155,.06,.185)),ell(E3,(.05,0,-.135),(.085,.052,.085)),.06)
        ear=smax(ear,-ell(E3,(.105,-.068,.045),(.105,.062,.132)),.022)
        ear=smin(ear,cap(E3,(.075,-.012,-.06),(.165,-.012,.06),.017,.013),.025);ear=smin(ear,ell(E3,(.012,-.035,-.03),(.03,.03,.045)),.03)
        d=smin(d,ear,.05)
        d=smin(d,cap(P,(0,.12,-.6),(0,.16,-1.55),.33,.38),.14)
        e=Q-np.array([ex,ey,ez],'f4');de=np.linalg.norm(e,axis=-1);d=smax(d,-(de-er*1.02),.07)
        u=e[...,0]/er;op=st.get('open',1);hu=er*(.80*op*(1-.93*u*u)-.02*u);hl=-er*(.66*(1-.93*u*u)+.03*u)
        sh=de-er*1.085;up=smax(sh,(hu-e[...,2])*.8,.02);lo=smax(sh,(e[...,2]-hl)*.8,.02);lid=np.minimum(up,lo);d=smin(d,np.where(y<.1,lid,9),.085)
        w=np.clip(1-(ax/.25)**4,0,1)*(y<-.35);dz=z-mz(x);d=d+w*(.05*np.exp(-(dz/.017)**2)-.030*np.exp(-((dz-.05)/.036)**2)-.036*np.exp(-((dz+.058)/.042)**2))
        if o.get('laugh'):
            zu=mz(x)+.012;zl=mz(x)-.185*o['laugh']*np.clip(1-(x/.235)**2,0,1);c=np.maximum(zl-z,z-zu)*.85;c=np.maximum(np.maximum(c,y+.36),(ax-.222)*.9);d=np.where(y<-.3,smax(d,-c,.03),d)
        d=d+.02*np.exp(-((ax-.29)/.035)**2-((z+.46)/.05)**2)*(y<-.35)
        return d
    v,f=iso(fn,(-1.2,-1.2,-1.5),(1.2,1.06,1.16),st.get('res',150))
    base=np.array(lin(o['skin']));col=np.tile(base,(len(v),1));ax=np.abs(v[:,0])
    bl=.6*np.exp(-((ax-.42)/.2)**2-((v[:,2]+.24)/.15)**2)*(v[:,1]<-.2)+.5*np.exp(-((v-np.array([0,-1.02,-.17]))**2).sum(1)/.018)+.38*np.clip((ax-.9)/.12,0,1)*(np.abs(v[:,2])<.3)
    col=col*(1-bl[:,None]*.5)+np.array([.75,.19,.12])*bl[:,None]*.5*np.clip(base[0]*1.6,.3,1);dz=v[:,2]-mz(v[:,0]);lp=np.exp(-((dz+.008)/.068)**4)*np.clip(1-(ax/.24)**4,0,1)*(v[:,1]<-.45);lc=base*np.array([.92,.48,.46]);col=col*(1-lp[:,None]*.75)+lc*lp[:,None]*.75
    ys=v[(ax<.03)&(np.abs(dz-.07)<.03),1].min()
    if o.get('laugh'):
        X=v[:,0];zu=mz(X)+.012;zl=mz(X)-.185*o['laugh']*np.clip(1-(X/.235)**2,0,1);ins=(v[:,2]<zu+.03)&(v[:,2]>zl-.03)&(ax<.25)&(v[:,1]>ys+.085+ax**2*1.5)&(v[:,1]<-.3);col[ins]=(.16,.018,.018)
    hs=st['hs'];g=bpy.data.objects.new('head',None);bpy.context.collection.objects.link(g);g.parent=par;g.location=(0,-.01,st['hz']);g.scale=(hs,)*3;g.rotation_euler=o.get('hrot',(0,0,0))
    h=poly('headmesh',v,f,skinmat(),col,par=g);md=h.modifiers.new('s','SMOOTH');md.factor=.5;md.iterations=3
    if o.get('laugh'):
        tm,tt,tb=nt('teeth');tb.inputs['Base Color'].default_value=(.86,.82,.74,1);tb.inputs['Roughness'].default_value=.18;tb.inputs['Subsurface Weight'].default_value=.2;tb.inputs['Subsurface Scale'].default_value=.01
        def tf(P):
            x=P[...,0];q=np.stack([x,P[...,1],P[...,2]-1.0*x*x],-1);d=ell(q,(0,ys+.33,-.505),(.27,.27,.075));return d+.006*np.exp(-((np.mod(x+.0375,.075)-.0375)/.007)**2)
        tv,tfc=iso(tf,(-.3,ys-.02,-.62),(.3,ys+.35,-.36),110);poly('teeth',tv,tfc,tm,par=g)
        gm=plain('#c2524e',.35,12,.2);uv_=iso(lambda P:ell(P,(0,ys+.29,-.672),(.14,.19,.045)),(-.2,ys,-.75),(.2,ys+.5,-.55),40);poly('tongue',uv_[0],uv_[1],gm,par=g)
    em=eyemat(o['iris']);gz=o.get('gaze',(0,0))
    for q in E:
        bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=40,radius=1);e=bpy.context.object;e.data.shade_smooth();vs=e.data.vertices
        for w in vs:
            r=math.hypot(w.co.x,w.co.z)
            if w.co.y<0 and r<.6: w.co.y-=.07*(1-(r/.6)**2)
        e.data.materials.append(em);e.parent=g;e.location=q;e.scale=(er,)*3;e.rotation_euler=(gz[1],0,gz[0]-(-1 if q[0]<0 else 1)*.05)
        for hx,hz_,hr_ in((-.19,.27,.044),(.19,-.21,.019)):
            bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=12,radius=hr_);c_=bpy.context.object;c_.data.shade_smooth();c_.scale=(1,.25,1);gm_=glint();c_.data.materials.append(gm_);c_.parent=g;d_=Vector((hx+math.sin(gz[0])*.95,0,hz_));d_.y=-math.sqrt(max(.01,1.06-d_.x**2-d_.z**2));c_.location=Vector(q)+d_*er;c_.rotation_euler=(0,0,math.atan2(d_.x,-d_.y))
    hm=hairmat(o['mel'],o.get('red',.35))
    # brows and lashes
    B=[];tree=cKDTree(v)
    for s in(-1,1):
        n=420;t=rng.random(n);x=ex*.42+t*(ex*1.15);z=ez+er*1.36+.085+.05*np.sin(t*3.1)-.085*t**1.5+rng.normal(0,.019,n)*(1.15-t*.7)+o.get('brow',0)*(.5-t)*.2;p=np.stack([s*x,np.full(n,-.8),z],1)
        for _ in range(3): dd,i=tree.query(np.stack([p[:,0],p[:,1],p[:,2]],1),k=1);p[:,1]=v[i][:,1]
        dr=np.stack([np.full(n,s*.85),np.full(n,-.12),.32-t*.75],1);dr/=np.linalg.norm(dr,axis=1)[:,None];k=5;B.append(p[:,None]+dr[:,None]*np.linspace(0,.10,k)[None,:,None]+np.array([0,-.018,0])*np.sin(np.linspace(0,3.1,k))[None,:,None]+np.array([0,-.004,0]))
    strands('brow',np.concatenate(B),.0065,hm,g)
    La=[]
    for s in(-1,1):
        n=30;u=np.linspace(-.1,.97,n);hu=er*(.80*st.get('open',1)*(1-.93*u*u)-.02*u);R=er*1.085;yy=-np.sqrt(np.maximum(R*R-(u*er)**2-hu**2,0));p=np.stack([s*(ex+u*er),ey+yy,ez+hu],1);k=6;t=np.linspace(0,1,k);l=(.028+.05*np.clip(u+.4,0,1))*st.get('lash',1);La.append(p[:,None]+np.stack([s*u[:,None]*l[:,None]*t*.7,-l[:,None]*t*.9,l[:,None]*(t**2*.9-.25*t)],-1))
    strands('lash',np.concatenate(La),.0055,hm,g)
    LL=[]
    for s in(-1,1):
        u=np.linspace(-.93,1.0,40);hu=er*(.80*st.get('open',1)*(1-.93*u*u)-.02*u)-.004;R=er*1.10;yy=-np.sqrt(np.maximum(R*R-(u*er)**2-hu**2,0));LL.append(np.stack([s*(ex+u*er),ey+yy,ez+hu],1))
    lo=strands('lashline',np.stack(LL),.019,hm,g);lo.data.attributes['radius'].data.foreach_set('value',np.tile(.008+.013*np.sin(np.linspace(.35,2.7,40)),2).astype('f4'))
    # scalp hair
    if not o.get('wrap'):
        d=(v-C)/CR;d/=np.linalg.norm(d,axis=1)[:,None];fr=-d[:,1]/np.maximum(np.hypot(d[:,0],d[:,1]),1e-3);th=np.where(fr>0,-.02+.44*np.clip(fr*1.3,0,1)**1.6,.0+.55*fr)+.03*np.sin(d[:,0]*9);w=((d[:,2]>th+rng.normal(0,.015,len(v)))&(np.abs(v[:,0])<.89)&(v[:,2]>-.35)).astype(float)
        n=st.get('nh',26000);r,_=sample(v,f,w,n);cur=o.get('curly');dd=(r-C)/CR;fz=np.clip(-dd[:,1],0,1)
        tp=np.clip((dd[:,2]-.25)/.45,0,1);L=rng.uniform(.75,1.1,n)*(.17+.47*tp+.05*fz)*o.get('len',1)*(1.3 if cur else 1)
        ng=o.get('locks',330 if cur else 210);gi=rng.choice(n,ng,replace=False);sg=16 if cur else 12
        GL=L[gi]*rng.uniform(.8,1.25,ng)
        G=grow(r[gi],GL,dict(lift=.09 if cur else .05,part=o.get('part',.8),quiff=.05 if cur else .16,ph=o.get('seed',0)*1.7,grav=.5 if cur else .95,rnd=.30 if cur else .24),sg)
        t=np.linspace(0,1,sg)
        if cur:
            T=np.gradient(G,axis=1);T/=np.maximum(np.linalg.norm(T,axis=2,keepdims=True),1e-6);u=np.cross(T,[.3,.2,1.]);u/=np.maximum(np.linalg.norm(u,axis=2,keepdims=True),1e-6);w2=np.cross(T,u);a=t[None]*6.28*rng.uniform(1.3,2.,ng)[:,None]+rng.uniform(0,6.28,ng)[:,None];am=.062*np.minimum(1,t*3)[None];G=G+(u*np.cos(a)[...,None]+w2*np.sin(a)[...,None])*am[...,None]
        dist,ix=cKDTree(r[gi]).query(r);off=r-r[gi][ix];sp=(1-t[None]**1.3*(.90 if not cur else .8))[...,None];P=G[ix]+off[:,None]*sp;ln=1-rng.uniform(0,.22,n)
        q_=ln[:,None]*t[None]*(sg-1);lo_=np.minimum(q_.astype(int),sg-2);fr_=(q_-lo_)[...,None];rw=np.arange(n)[:,None];P=P[rw,lo_]*(1-fr_)+P[rw,lo_+1]*fr_;P+=np.cumsum(rng.normal(0,.0016,P.shape),1)
        P=np.concatenate([P[:,:1]*1.,P[:,1:]],1)
        hv=d[:,2]>th+.03;kf=hv[f].all(1)&(np.abs(v[f][:,:,0]).max(1)<.88);used=np.unique(f[kf]);re=np.full(len(v),-1);re[used]=np.arange(len(used));cp=C+(v[used]-C)*1.012;poly('cap',cp,re[f[kf]],plain('#17100d' if o['mel']>.9 else '#2a160d',.8,40,.3),par=g)
        strands('hair',P,(.0052 if cur else .0046)*st.get('hr',1),hm,g)
    if o.get('band'):
        a=np.linspace(0,6.2832,120);tz=.47-.17*np.sin(a);ff=np.sqrt(1-((tz-.24)/.86)**2)*1.075;q=np.stack([np.cos(a)*.875*ff,.06+np.sin(a)*.925*ff,tz],1);tube('band',q,[.05,.05],cloth(o['band']),g,.02,1,na=16,n=200).scale=(1,1,1)
    return g
# ---------- body
def lathe(name,prof,mat,a0=0,a1=6.2832,na=260,nz=150,fold=lambda t,a,z:0,gap=None,par=None,thick=0,yr=.76):
    z=np.linspace(prof[0][0],prof[-1][0],nz);pr=np.array(prof);from scipy.interpolate import PchipInterpolator as PI;R=PI(pr[:,0],pr[:,1])(z);YR=PI(pr[:,0],pr[:,2])(z) if pr.shape[1]>2 else np.full(nz,yr)
    full=gap is None;V=[];UV=[]
    for i in range(nz):
        g=0 if full else gap(z[i]);a=np.linspace(-math.pi/2+g,1.5*math.pi-g,na,endpoint=not full);r=R[i]*(1+fold(i/(nz-1),a,z[i]));V.append(np.stack([np.cos(a)*r,np.sin(a)*r*YR[i],np.full(na,z[i])],1));UV.append(np.stack([a*.25,np.full(na,z[i])],1))
    V=np.concatenate(V);UV=np.concatenate(UV);F=[]
    for i in range(nz-1):
        for j in range(na if full else na-1): k=(j+1)%na;F.append((i*na+j,i*na+k,(i+1)*na+k,(i+1)*na+j))
    o=poly(name,V,np.array(F),mat,par=par);u=o.data.uv_layers.new();idx=np.empty(len(o.data.loops),'i4');o.data.loops.foreach_get('vertex_index',idx);u.data.foreach_set('uv',UV[idx].astype('f4').ravel())
    if thick: s=o.modifiers.new('t','SOLIDIFY');s.thickness=thick;s.offset=0
    return o
def tube(name,pts,rad,mat,par,wr=.06,seed=0,na=48,n=90):
    from scipy.interpolate import CubicSpline as CS;pts=np.array(pts,float);t0=np.linspace(0,1,len(pts));t=np.linspace(0,1,n);p=CS(t0,pts)(t);r=np.interp(t,np.linspace(0,1,len(rad)),rad);T=np.gradient(p,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];ref=np.array([0,1,.01]);u=np.cross(T,ref);u/=np.linalg.norm(u,axis=1)[:,None];w=np.cross(T,u);a=np.linspace(0,6.2832,na,endpoint=False);V=[];UV=[]
    el=np.exp(-((t-.5)/.16)**2)+.7*np.exp(-((t-.92)/.12)**2)+.35
    for i in range(n):
        f=1+wr*el[i]*np.sin(t[i]*46+np.sin(a*2+seed)*2.2+seed)*(.6+.4*np.cos(a+seed))+.03*np.sin(a*5+seed*2+t[i]*5);V.append(p[i]+(u[i]*np.cos(a)[:,None]+w[i]*np.sin(a)[:,None])*(r[i]*f)[:,None]);UV.append(np.stack([a*.08,np.full(na,t[i]*.55)],1))
    V=np.concatenate(V);UV=np.concatenate(UV);F=[(i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j) for i in range(n-1) for j in range(na)]
    o=poly(name,V,np.array(F),mat,par=par);q=o.data.uv_layers.new();idx=np.empty(len(o.data.loops),'i4');o.data.loops.foreach_get('vertex_index',idx);q.data.foreach_set('uv',UV[idx].astype('f4').ravel());s=o.modifiers.new('t','SOLIDIFY');s.thickness=.008;return o
def hand(par,loc,d,palm,skin,side,curl=.3,spread=.10):
    def fn(P):
        x,y,z=P[...,0],P[...,1],P[...,2]
        h=smin(ell(P,(-.02,.0,-.42),(.36,.165,.42)),ell(P,(-.20,-.07,-.34),(.17,.15,.28)),.12);h=smin(h,ell(P,(.02,.0,-.68),(.38,.135,.2)),.1)
        for i in range(4):
            bx=-.285+i*.19;bz=[-.80,-.84,-.81,-.72][i];L=[.27,.30,.28,.21][i];a=(i-1.35)*spread;c=curl*(.75+.22*i);w=[.103,.106,.102,.092][i];p=np.array([bx,-.0,bz]);an=c*.55
            for k in range(3):
                ln=L*[1.,.78,.62][k];q=p+ln*np.array([math.sin(a)*math.cos(an),-math.sin(an),-math.cos(an)*math.cos(a)]);h=smin(h,cap(P,p,q,w*(1-.07*k),w*(1-.07*(k+1))),.05 if k==0 else .018);p=q;an+=c*[1.,.75,.6][k]
        a0=np.array([-.24,-.07,-.30]);a1=np.array([-.46,-.17,-.52]);a2=np.array([-.55,-.24,-.74]);a3=np.array([-.555,-.29,-.92]);h=smin(h,cap(P,a0,a1,.135,.118),.1);h=smin(h,cap(P,a1,a2,.112,.10),.03);h=smin(h,cap(P,a2,a3,.10,.082),.02)
        return smin(h,cap(P,(0,.0,-.18),(0,.02,.6),.205,.22),.14)
    v,f=iso(fn,(-.85,-1.0,-1.9),(.75,.35,.6),130)
    b=np.array(lin(skin));kn=np.clip((-v[:,2]-1.25)*1.1,0,1)*.35;col=b*(1-kn[:,None]*.4)+np.array([.62,.2,.13])*(kn*.4)[:,None]*max(.4,b[0]*1.5)
    v=v*np.array([side,1,1])
    if side<0:f=f[:,::-1]
    o=poly('hand',v,f,skinmat(),col,par=par);z=-Vector(d).normalized();y=-Vector(palm);y=(y-z*y.dot(z)).normalized();x=y.cross(z);from mathutils import Matrix
    o.matrix_local=Matrix.Translation(loc)@Matrix((x,y,z)).transposed().to_4x4()@Matrix.Scale(.108,4);md=o.modifiers.new('s','SMOOTH');md.factor=.4;md.iterations=2;return o
def person(o,st,loc,rz):
    g=bpy.data.objects.new('p',None);bpy.context.collection.objects.link(g);g.location=loc;g.rotation_euler=(0,0,rz);s=o.get('s',1);g.scale=(s,)*3;ph=o.get('seed',0);felt=st.get('felt',False)
    R=np.random.default_rng(ph+9);A=[(int(R.integers(5,9)),R.uniform(0,6.28)),(int(R.integers(10,15)),R.uniform(0,6.28)),(int(R.integers(17,23)),R.uniform(0,6.28))]
    def fold(k):
        def f(t,a,z):
            low=np.clip((.86-z)/.8,0,1);b=k*low**.8*(.075*np.sin(A[0][0]*a+A[0][1])+.05*np.sin(A[1][0]*a+A[1][1]+z*2)+.022*np.sin(A[2][0]*a+A[2][1]));return b+.014*np.sin(z*60+3*np.sin(a*2+ph)+a)*np.exp(-((z-.92)/.09)**2)+.008*np.sin(z*26+np.sin(a*3+ph)*3)*(z>.95)
        return f
    tm=cloth(o['tunic'],felt=felt);cm=cloth(o['cloak'],.7,felt)
    lathe('tunic',[(.045,.285,.85),(.3,.245,.84),(.62,.195,.8),(.84,.168,.78),(.98,.176,.76),(1.09,.172,.72),(1.17,.135,.72),(1.21,.095,.85),(1.235,.074,.98)],tm,fold=fold(1),par=g,thick=.008)
    lathe('cloak',[(.07,.35,.86),(.35,.295,.86),(.7,.232,.86),(.95,.207,.86),(1.08,.20,.8),(1.165,.165,.78),(1.215,.122,.92),(1.245,.112,1.02)],cm,fold=lambda t,a,z:fold(1.25)(t,a+.7,z)+.01,gap=lambda z:.34+.25*np.clip((1.1-z)/1.,0,1)+.04*math.sin(z*9+ph)+(.12 if z>1.2 else 0)*(z-1.2)/.06,par=g,thick=.016)
    bm=plain(o.get('belt','#5a3420'),.55,30,.4);b=lathe('belt',[(.80,.176,.79),(.815,.186,.79),(.845,.187,.79),(.86,.178,.79)],bm,fold=lambda t,a,z:.01*np.sin(a*7+z*90),par=g,nz=16,thick=.012)
    for i,q in enumerate((-1,1)):
        ar=o.get('arms',[None,None])[i] or [(.172,0,1.135),(.255,.02,.93),(.235,-.09,.735)];p=[(q*a,b,c) for a,b,c in ar]
        p[0]=(q*.125,.0,1.135);sb=bpy.data.objects;tube('sleeve',[p[0],(q*.185,.0,1.10)]+p[1:],[.060,.082,.074,.074,.084,.098],cm,g,.05,ph+i*3);tube('cuff',[(np.array(p[-2])*.25+np.array(p[-1])*.75),p[-1],np.array(p[-1])*1.12-np.array(p[-2])*.12],[.052,.055,.057],tm,g,.03,ph,n=20)
        d=Vector(p[-1])-Vector(p[-2]);D=d.normalized()
        up_=D.z>.35;pd=o.get('palm',[None,None])[i] or ((0,-1,.1) if up_ else ((-q,-.25,0) if D.z<-.6 else (-q*.3,.55,-1)))
        hd=Vector(o.get('hdir',[None,None])[i] or D);hand(g,Vector(p[-1])+D*.012,hd,pd,o['skin'],-q,o.get('curl',[.35,.35])[i],.16 if up_ else .05)
        poly_sh=plain('#4a2f1e',.6,25,.4);v,f=iso(lambda P:smin(ell(P,(0,-.4,.0),(.42,.75,.34)),ell(P,(0,.2,.1),(.36,.5,.42)),.2),(-.6,-1.3,-.4),(.6,.8,.7),36);sh=poly('shoe',v,f,poly_sh,par=g);sh.scale=(.13,)*3;sh.location=(q*.1,-.13,.042)
    if o.get('bag'):
        v,f=iso(lambda P:smin(ell(P,(0,0,0),(.8,.45,.85)),cap(P,(0,0,.7),(0,0,1.05),.3,.42),.2),(-1.2,-1,-1.2),(1.2,1,1.6),60);v=v*(1+.03*np.sin(v[:,2:]*9+v[:,:1]*7));bg=poly('bag',v,f,cloth('#8a6238',.5),par=g);bg.scale=(.13,)*3;bg.location=(.29,-.02,.62)
        tube('strap',[(.29,-.06,.74),(.2,-.215,.95),(.03,-.19,1.12),(-.10,-.09,1.235),(-.11,.1,1.235),(.1,.21,1.0),(.3,.05,.76)],[.011]*3,plain('#5b3a22'),g,.02,1,na=10,n=80)
    if felt:
        for ob in list(g.children):
            if ob.name.startswith(('tunic','cloak','sleeve','cuff')):
                m=ob.data;v=np.empty(len(m.vertices)*3,'f4');m.vertices.foreach_get('co',v);v=v.reshape(-1,3);q=np.array([p.vertices[:] for p in m.polygons]);f=np.concatenate([q[:,:3],q[:,[0,2,3]]]);n=9000 if ob.name[0] in 'tc' and ob.name[1]!='u' else 2500;rt,nr=sample(v,f,np.ones(len(v)),n);k=5;dr=nr+rng.normal(0,.8,(n,3));t=np.linspace(0,.016,k)[None,:,None];cv=rng.normal(0,.006,(n,3))[:,None]*np.sin(np.linspace(0,3,k))[None,:,None];strands('fuzz',rt[:,None]+dr[:,None]*t+cv,.00035,m.materials[0],g)
    h=head(g,o,st);return g
