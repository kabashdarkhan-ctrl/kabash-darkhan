# soft storybook nature: big folded leaves, blossom, smooth boulders, hazy peach mountains, vines, blurred flower frame. exec'd at the end of nur_lib.py
PAL={'#a37d5c':'#cb8c66','#a88160':'#bd8461','#a07a5a':'#c9967a','#c79c6b':'#e3bb95','#c9a873':'#ebc08c','#e0b878':'#f2cf98','#a9825f':'#d8966f','#8f9a78':'#c9b79a','#5b8038':'#527f3c','#6b4a30':'#8a6048'}
HZ=[];_night=[0]
_smat0=smat
def smat(col,rough=.92,scale=3.,bump=.5,dist=.05,amt=.25,snow=False,coord='Object'):
    green=int(col[3:5],16)>int(col[1:3],16);earth=col in PAL and not green and col!='#6b4a30'
    m=_smat0(PAL.get(col,col),.97 if earth else rough,scale,bump*(.45 if earth else 1),dist,amt*(.5 if earth else 1),snow,coord);t=m.node_tree;b=next(n for n in t.nodes if n.type=='BSDF_PRINCIPLED')
    if green: # every leaf gets its own shade
        g=N(t,'ShaderNodeNewGeometry');r=N(t,'ShaderNodeMapRange');r.inputs['To Min'].default_value=.62;r.inputs['To Max'].default_value=1.38;t.links.new(g.outputs['Random Per Island'],r.inputs['Value']);l=b.inputs['Base Color'].links[0].from_socket;v=N(t,'ShaderNodeVectorMath',operation='SCALE');t.links.new(l,v.inputs[0]);t.links.new(r.outputs[0],v.inputs['Scale'])
        M=lambda op,x,y: (lambda n:(t.links.new(x,n.inputs[0]) if hasattr(x,'node') else setattr(n.inputs[0],'default_value',x),t.links.new(y,n.inputs[1]) if hasattr(y,'node') else setattr(n.inputs[1],'default_value',y),n.outputs[0])[2])(N(t,'ShaderNodeMath',operation=op))
        at=N(t,'ShaderNodeAttribute');at.attribute_name='lf';sp=N(t,'ShaderNodeSeparateXYZ');t.links.new(at.outputs['Vector'],sp.inputs[0]);X=M('ABSOLUTE',sp.outputs[0],0.);Y=sp.outputs[1]
        mid=M('SUBTRACT',1.,M('MINIMUM',M('DIVIDE',X,.030),1.));fr=M('ABSOLUTE',M('SUBTRACT',M('FRACT',M('MULTIPLY',M('SUBTRACT',Y,M('MULTIPLY',X,.75)),5.),0.),.5),0.);side=M('MULTIPLY',M('SUBTRACT',1.,M('MINIMUM',M('DIVIDE',fr,.07),1.)),.45);ve=M('MULTIPLY',M('MULTIPLY',M('MAXIMUM',mid,side),sp.outputs[2]),.55)
        mx=N(t,'ShaderNodeMix',data_type='RGBA');t.links.new(ve,mx.inputs[0]);t.links.new(v.outputs[0],mx.inputs[6]);li=N(t,'ShaderNodeVectorMath',operation='MULTIPLY_ADD');t.links.new(v.outputs[0],li.inputs[0]);li.inputs[1].default_value=(1.7,1.6,1.4);li.inputs[2].default_value=(.10,.12,.03);t.links.new(li.outputs[0],mx.inputs[7]);t.links.new(mx.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.42
        tl=N(t,'ShaderNodeBsdfTranslucent');tc=N(t,'ShaderNodeVectorMath',operation='MULTIPLY');t.links.new(mx.outputs[2],tc.inputs[0]);tc.inputs[1].default_value=(1.7,1.5,.6);t.links.new(tc.outputs[0],tl.inputs[0]);o_=next(n for n in t.nodes if n.type=='OUTPUT_MATERIAL');xs=N(t,'ShaderNodeMixShader');xs.inputs[0].default_value=.30;t.links.new(b.outputs[0],xs.inputs[1]);t.links.new(tl.outputs[0],xs.inputs[2]);t.links.new(xs.outputs[0],o_.inputs[0])
    else: b.inputs['Sheen Weight'].default_value=.25;b.inputs['Sheen Roughness'].default_value=.6
    # aerial haze by distance to the camera
    o=next(n for n in t.nodes if n.type=='OUTPUT_MATERIAL');c=N(t,'ShaderNodeCameraData');q=N(t,'ShaderNodeMapRange');q.inputs['From Min'].default_value=20;q.inputs['From Max'].default_value=130;q.inputs['To Max'].default_value=.70;q.interpolation_type='SMOOTHERSTEP';t.links.new(c.outputs['View Distance'],q.inputs['Value']);e=N(t,'ShaderNodeEmission');e.inputs[0].default_value=(1,.62,.44,1);e.inputs[1].default_value=.72;x=N(t,'ShaderNodeMixShader');t.links.new(q.outputs[0],x.inputs[0]);t.links.new(o.inputs[0].links[0].from_socket,x.inputs[1]);t.links.new(e.outputs[0],x.inputs[2]);t.links.new(x.outputs[0],o.inputs[0]);HZ.append(e)
    return m
_world0=world
def world(elev=7,rot=230,k=.30):
    bg,sk=_world0(elev,rot,k);t=S.world.node_tree;m=N(t,'ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY');m.inputs[0].default_value=.55;m.inputs[7].default_value=(1.28,.98,.86,1);t.links.new(sk.outputs[0],m.inputs[6]);t.links.new(m.outputs[2],bg.inputs[0]);return bg,sk
def night(k=.55,stars=True):
    # deep blue sky with a violet-rose horizon, a soft milky way and stars of many sizes
    _night[0]=1;w=bpy.data.worlds.new('w');S.world=w
    try:w.use_nodes=True
    except Exception:pass
    t=w.node_tree;bg=next(n for n in t.nodes if n.type=='BACKGROUND');bg.inputs[1].default_value=k;tc=N(t,'ShaderNodeTexCoord');G=tc.outputs['Generated'];sp=N(t,'ShaderNodeSeparateXYZ');t.links.new(G,sp.inputs[0])
    def M(op,*a):
        n=N(t,'ShaderNodeMath',operation=op)
        for q,x in zip(n.inputs,a):
            if hasattr(x,'node'): t.links.new(x,q)
            else: q.default_value=x
        return n.outputs[0]
    rp=N(t,'ShaderNodeValToRGB');e=rp.color_ramp.elements;e[0].position=0.;e[0].color=(.30,.15,.27,1);e[1].position=.75;e[1].color=(.006,.012,.055,1)
    for p,c in((.10,(.17,.11,.30,1)),(.24,(.045,.070,.235,1)),(.45,(.014,.030,.125,1))): x=e.new(p);x.color=c
    t.links.new(sp.outputs[2],rp.inputs[0]);col=rp.outputs[0]
    if stars:
        up=M('MULTIPLY',M('SUBTRACT',sp.outputs[2],.05),6.);up=M('MINIMUM',M('MAXIMUM',up,0.),1.)
        dt=N(t,'ShaderNodeVectorMath',operation='DOT_PRODUCT');t.links.new(G,dt.inputs[0]);dt.inputs[1].default_value=(.74,-.22,.63);nz=N(t,'ShaderNodeTexNoise');nz.inputs['Scale'].default_value=5.;nz.inputs['Detail'].default_value=7;t.links.new(G,nz.inputs['Vector'])
        band=M('EXPONENT',M('MULTIPLY',M('POWER',M('MULTIPLY',M('ADD',M('SUBTRACT',dt.outputs['Value'],.42),M('MULTIPLY',M('SUBTRACT',nz.outputs[0],.5),.45)),5.),2.),-1.));mw=M('MULTIPLY',M('MULTIPLY',band,M('POWER',nz.outputs[0],1.6)),up)
        def add(c,f,rgb):
            v=N(t,'ShaderNodeVectorMath',operation='MULTIPLY_ADD');cx=N(t,'ShaderNodeCombineXYZ')
            for q in range(3): t.links.new(f,cx.inputs[q])
            t.links.new(cx.outputs[0],v.inputs[0]);v.inputs[1].default_value=rgb;t.links.new(c,v.inputs[2]);return v.outputs[0]
        col=add(col,mw,(.24,.20,.42))
        for sc,rad,den,br in((230.,.19,.42,3.),(105.,.14,.32,10.),(42.,.085,.20,30.)):
            vo=N(t,'ShaderNodeTexVoronoi');vo.inputs['Scale'].default_value=sc;t.links.new(G,vo.inputs['Vector']);sc3=N(t,'ShaderNodeSeparateXYZ');t.links.new(vo.outputs['Color'],sc3.inputs[0]);R=sc3.outputs[0];on=M('LESS_THAN',R,den);size=M('ADD',M('MULTIPLY',sc3.outputs[1],rad*.7),rad*.3);f=M('MAXIMUM',M('SUBTRACT',1.,M('DIVIDE',vo.outputs['Distance'],size)),0.);f=M('MULTIPLY',M('MULTIPLY',M('POWER',f,1.6),on),M('MULTIPLY',up,M('ADD',M('MULTIPLY',sc3.outputs[2],.8),.2)))
            col=add(col,f,(br,br*.93,br*.80) if sc!=105 else (br*.82,br*.92,br))
    t.links.new(col,bg.inputs[0]);return bg
_LS=((.20,-.13),(.42,.02),(.475,.25),(.37,.53),(.18,.82));_LM=(0,.20,.42,.66,.88)
_L=[(0,b) for b in _LM]+[(0,1.10)]+[(-a,b) for a,b in _LS]+[(a,b) for a,b in _LS]
_LF=[f for o,q in((6,1),(11,-1)) for f in [((0,o,o+1,1)[::q]),((1,o+1,o+2,2)[::q]),((2,o+2,o+3,3)[::q]),((3,o+3,o+4,4)[::q]),((4,o+4,5)[::q])]]
def leafmesh(P,D,Nn,s):
    # heart-shaped leaves, cupped along the middle vein and drooping to the tip: P base, D direction, Nn normal, s length
    D=D/np.linalg.norm(D,axis=1,keepdims=True);U=np.cross(D,Nn);U/=np.maximum(np.linalg.norm(U,axis=1,keepdims=True),1e-6);W=np.cross(U,D);n=len(P);s=s[:,None]
    V=np.stack([P+s*(a*U+b*D+(.38*abs(a)-.24*max(b,0)**2)*W) for a,b in _L],1).reshape(-1,3);F=(np.arange(n)[:,None]*16).tolist();return V,[[q[0]+i for i in f] for q in F for f in _LF]
def leafpoly(name,VF,mat,par=None):
    V,F=VF;o=poly(name,V,F,mat,par=par);a=o.data.attributes.new('lf','FLOAT_VECTOR','POINT');a.data.foreach_set('vector',np.tile(np.array([(a_,b_,1.) for a_,b in _L for b_ in[b]],'f4'),(len(V)//16,1)).ravel());return o
def bloom(P,Nn,s,r,rings=((5,1.,.25),(5,.62,.42))):
    V=[];F=[]
    for p,n,q in zip(P,Nn,s):
        n=Vector(n).normalized();R=n.to_track_quat('Z','Y').to_matrix();a0=r.uniform(0,6)
        for k,(m,sc,cup) in enumerate(rings):
            for j in range(m):
                a=a0+k*.6+j/m*6.283;i=len(V)
                for da,rad,z in((0,.08,0),(-.42,.52,.45),(-.30,.95,.95),(0,1.05,1.),(.30,.95,.95),(.42,.52,.45)): V.append(tuple(Vector(p)+R@Vector((math.cos(a+da)*rad*sc*q,math.sin(a+da)*rad*sc*q,z*cup*q))))
                F.append((i,i+1,i+2,i+3));F.append((i,i+3,i+4,i+5))
    return V,F
_pink=[None]
def pink():
    if _pink[0] is None: _pink[0]=smat('#f0a3ad',.7,20,.1,.002,.12);b=next(n for n in _pink[0].node_tree.nodes if n.type=='BSDF_PRINCIPLED');b.inputs['Subsurface Weight'].default_value=.15
    return _pink[0]
def tree(mat_leaf,mat_trunk,seed=1,nl=2300,h=2.6,blossom=70):
    r=np.random.default_rng(seed);root=empty();tube('trunk',[(0,0,-.1),(.10,.02,h*.25),(-.07,.03,h*.5),(.04,0,h*.8)],[.24,.15,.12,.05],mat_trunk,root,.10,seed,na=20,n=40)
    B=[(0,0,h*1.02,.74)]+[(math.cos(a)*.74,math.sin(a)*.74,h*.78+r.uniform(-.14,.22),r.uniform(.46,.62)) for a in np.linspace(0,6.28,7)[:-1]+r.uniform(0,1)]
    for b in B[1:]: tube('br',[(0,0,h*.42),(b[0]*.4,b[1]*.4,h*.55),(b[0]*.9,b[1]*.9,b[2])],[.07,.05,.02],mat_trunk,root,.05,seed,na=10,n=14)
    B=np.array(B);d=r.normal(size=(nl,3));d/=np.linalg.norm(d,axis=1,keepdims=True);b=B[np.arange(nl)%len(B)];C=lambda q:b[:,:3]+d*b[:,3:]*q[:,None]*[1,1,.84];P=C(r.uniform(.72,1.06,nl))
    leafpoly('leaves',leafmesh(P,d*.55+[0,0,-.75]+r.normal(size=(nl,3))*.35,d+r.normal(size=(nl,3))*.25,r.uniform(.17,.29,nl)),mat_leaf,root)
    for q in B: ball(q[:3],q[3]*.74,mat_leaf,(1,1,.84),root,3)
    if blossom: k=r.choice(nl,blossom,False);V,F=bloom((b[k,:3]+d[k]*b[k,3:]*1.07*[1,1,.84]),d[k],r.uniform(.055,.10,blossom),r);poly('blossom',V,F,pink(),par=root)
    return root
def rocks(n,area,mat,rr=(.05,.25),H=lambda x,y:0,avoid=None,seed=1):
    r=random.Random(seed);base=[]
    for k in range(5):
        v,f=iso(lambda P:np.linalg.norm(P*[1,1.12,1.42],axis=-1)-.86+.17*noise3(P,1.5,40+k,1),(-1.3,)*3,(1.3,)*3,34);o=poly('rock',v,f,mat);o.location=(0,0,-50);base.append(o)
    i=c=0
    while i<n and c<n*20:
        c+=1;x=r.uniform(area[0],area[1]);y=r.uniform(area[2],area[3]);s=r.uniform(*rr)
        if avoid and avoid(x,y,s): continue
        inst(base[i%5],(x,y,float(H(x,y))+s*.22),r.uniform(0,6.3),s)
        if s>rr[0]+.45*(rr[1]-rr[0]): inst(base[(i+2)%5],(x+s*1.0*math.cos(i),y+s*1.0*math.sin(i),float(H(x,y))+s*.08),r.uniform(0,6),s*.48)
        i+=1
def hills(mat,seed=2,y0=45,y1=120,x=95,hmax=26,n=16):
    # rounded, overlapping mountains
    r=random.Random(seed);C=[(r.uniform(-x,x)*.92,r.uniform(y0+14,y1-10),r.uniform(.45,1)*hmax,r.uniform(9,17)) for _ in range(n)]
    def H(X,Y):
        h=np.zeros_like(X)
        for a,b,c,w in C: q=c*np.exp(-(np.hypot(X-a,(Y-b)*1.1)/w)**2);k=2.2;h=np.log(np.exp(h/k)+np.exp(q/k)-1+1e-9)*k
        return h*(1+.09*noise2(X,Y,13,seed+3,2))-.4
    return field(H,-x,x,y0-7,y1,230,140,mat,'hills')
def flowers(n,area,cols,H=lambda x,y:0,avoid=None,seed=3,h=(.12,.3)):
    r=random.Random(seed);rn=np.random.default_rng(seed);st=smat('#5d8a35',.7,20,.1,.002);out=[];bases=[]
    for c in ('#f0a3ad','#fbe6dc',*cols):
        V,F=bloom([(0,0,0)],[(0,0,1)],[1.],rn,((6,1.,.30),(5,.68,.50),(4,.36,.62)));o=poly('petal',V,F,smat(c,.65,30,.1,.002,.1));o.location=(0,0,-50);bases.append(o)
    mid=ball((0,0,-50),.17,plain('#e9b13c',.6),(1,1,.8),None,2);stem=cyl((0,0,-51),(0,0,-50),.012,st,n=6);V,F=leafmesh(np.zeros((3,3)),np.array([(math.cos(a),math.sin(a),.7) for a in(0,2.1,4.2)]),np.array([(0,0,1.)]*3),np.full(3,1.));lf=leafpoly('fl',(V,F),st);lf.location=(0,0,-50);i=0
    while i<n:
        x=r.uniform(area[0],area[1]);y=r.uniform(area[2],area[3]);i+=1
        if avoid and avoid(x,y,.1): continue
        g=empty((x,y,float(H(x,y))));hh=r.uniform(*h);s=r.uniform(.065,.105);p=inst(bases[i%len(bases)],(0,0,hh),0,s,g);p.rotation_euler=(r.uniform(-.1,.7),r.uniform(-.3,.3),r.uniform(0,6));inst(mid,(0,-.006,hh+.022),0,s,g);inst(stem,(0,0,hh/2),0,(1,1,hh),g);inst(lf,(0,0,hh*.12),r.uniform(0,6),hh*.62,g);out.append(g)
    return out
# ---- hanging vines and the blurred frame of leaves and flowers near the lens
_vm=[None]
def vines(tops,lens=(.5,1.1),seed=4,size=(.09,.15),par=None,flower=.10):
    if _vm[0] is None: _vm[0]=smat('#527f3c',.5,9,.1,.004,.2)
    r=np.random.default_rng(seed);P=[];D=[];Q=[];BP=[]
    for p in tops:
        p=np.array(p,float);L=r.uniform(*lens);n=max(4,int(L/.055));a=r.uniform(0,6);pts=[]
        for i in range(n+1): u=i/n;pts.append(p+[.05*math.sin(a+u*5),.05*math.cos(a*1.3+u*4)-.03*u,-L*u])
        tube('vine',pts[::max(1,n//6)]+[pts[-1]],[.009]*len(pts[::max(1,n//6)])+[.004],_vm[0],par,.02,1,na=6,n=16)
        for i,q in enumerate(pts[1:]):
            sd=1 if i%2 else -1;P.append(q);D.append((sd*.75+r.normal()*.2,-.25+r.normal()*.2,-.65));Q.append((r.normal()*.25,-1,.35+r.normal()*.2))
            if r.uniform()<flower: BP.append(q+[0,-.04,0])
    P=np.array(P);o=leafpoly('vleaf',leafmesh(P,np.array(D),np.array(Q),r.uniform(*size,len(P))),_vm[0],par)
    if BP: poly('vbloom',*bloom(BP,[(0,-1,.2)]*len(BP),r.uniform(.04,.065,len(BP)),r),pink(),par=par)
def drape(obj,xs,z0,lens=(.4,1.0),seed=4,off=.05,**k):
    # hang vines on the front of a rock: cast from the front at height z0(x)
    bpy.context.view_layer.update();T=[]
    for x in xs:
        z=z0(x) if callable(z0) else z0;hs=[obj.ray_cast(Vector((x,-20,z-q)),Vector((0,1,0))) for q in(0,.12,.25,.4,.55)];ys=[h[1].y for h in hs if h[0] and h[1].y<hs[0][1].y+.8]
        if hs[0][0]: T.append((x,min(ys)-off-.05,z))
    if T: vines(T,lens,seed,par=obj,**k)
def frame_leaves(corners='bl br tr',seed=8,d=.30):
    # soft, out-of-focus branches fixed to the camera
    if _vm[0] is None: _vm[0]=smat('#527f3c',.5,9,.1,.004,.2)
    r=np.random.default_rng(seed);g=empty((0,0,0),co);hw=d*18/cam.lens;hh=hw*9/16
    for c in corners.split():
        sx=-1 if c[1]=='l' else 1;sy=-1 if c[0]=='b' else 1;n=26;a=r.uniform(0,1.,n);P=np.column_stack([sx*(hw*(1.10-.34*a)),sy*(hh*(1.03+.05*a-.16*(1-a)*r.uniform(0,1,n))),-d+r.uniform(-.03,.03,n)]);D=np.column_stack([-sx*r.uniform(-.3,1.,n),-sy*r.uniform(.3,1.,n),r.normal(size=n)*.2]);k=hw/.33
        leafpoly('fleaf',leafmesh(P,D,np.array([(0,0,1.)]*n)+r.normal(size=(n,3))*.3,r.uniform(.036,.058,n)*k),_vm[0],g)
        m=3;B=np.column_stack([sx*hw*r.uniform(.86,1.02,m),sy*hh*r.uniform(.90,1.04,m),np.full(m,-d+.035)]);poly('fbloom',*bloom(B,np.array([(0,0,1.)]*m)+r.normal(size=(m,3))*.3,r.uniform(.026,.04,m)*k,r,((6,1.,.3),(5,.68,.5),(4,.36,.62))),pink(),par=g)
    return g
def finish(sh):
    if _night[0]:
        for e in HZ: e.inputs[0].default_value=(.10,.14,.34,1);e.inputs[1].default_value=.35

def street_vines(seed=9):
    r=random.Random(seed);bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();T=[]
    for sd in(-1,1):
        for y0 in(-.6,1.4,3.6,6.2):
            for k in range(6):
                y=y0+k*.13;z=2.75+r.uniform(-.1,.25);h=S.ray_cast(dg,Vector((sd*.5,y,z)),Vector((sd,0,0)))
                if h[0] and 1.2<abs(h[1].x)<6: T.append((h[1].x-sd*.10,y,z))
    if T: vines(T,(.5,1.25),seed,(.09,.14),flower=.16)
def moonrise(loc,r=2.3):
    m,t,b=nt('moon');tc=N(t,'ShaderNodeTexCoord');n=N(t,'ShaderNodeTexNoise');n.inputs['Scale'].default_value=.55;n.inputs['Detail'].default_value=5;t.links.new(tc.outputs['Object'],n.inputs['Vector']);rp=N(t,'ShaderNodeValToRGB');e=rp.color_ramp.elements;e[0].position=.42;e[0].color=(.62,.55,.46,1);e[1].position=.58;e[1].color=(1,.90,.72,1);t.links.new(n.outputs[0],rp.inputs[0]);em=N(t,'ShaderNodeEmission');em.inputs[1].default_value=1.9;t.links.new(rp.outputs[0],em.inputs[0]);o=next(x for x in t.nodes if x.type=='OUTPUT_MATERIAL');t.links.new(em.outputs[0],o.inputs[0]);mo=ball(loc,r,m,(1,1,1),None,5)
    h,t,b=nt('halo');tc=N(t,'ShaderNodeTexCoord');L=N(t,'ShaderNodeVectorMath',operation='LENGTH');t.links.new(tc.outputs['Object'],L.inputs[0]);q=N(t,'ShaderNodeMapRange');q.inputs['From Min'].default_value=r*.8;q.inputs['From Max'].default_value=r*5.5;q.inputs['To Min'].default_value=1;q.inputs['To Max'].default_value=0;t.links.new(L.outputs['Value'],q.inputs['Value']);p=N(t,'ShaderNodeMath',operation='POWER');p.inputs[1].default_value=3.4;t.links.new(q.outputs[0],p.inputs[0]);s=N(t,'ShaderNodeMath',operation='MULTIPLY');s.inputs[1].default_value=.62;t.links.new(p.outputs[0],s.inputs[0]);em=N(t,'ShaderNodeEmission');em.inputs[0].default_value=(.78,.72,.86,1);t.links.new(s.outputs[0],em.inputs[1]);tr=N(t,'ShaderNodeBsdfTransparent');ad=N(t,'ShaderNodeAddShader');t.links.new(em.outputs[0],ad.inputs[0]);t.links.new(tr.outputs[0],ad.inputs[1]);o=next(x for x in t.nodes if x.type=='OUTPUT_MATERIAL');t.links.new(ad.outputs[0],o.inputs[0])
    R=r*5.6;g=poly('halo',np.array([(-R,0,-R),(R,0,-R),(R,0,R),(-R,0,R)],float),[(0,1,2,3)],h);g.location=(loc[0],loc[1]+r*1.2,loc[2]);g.visible_shadow=False;return mo
