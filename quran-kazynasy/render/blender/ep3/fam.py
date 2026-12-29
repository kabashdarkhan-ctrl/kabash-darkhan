# the family of episode 3: ten elder brothers, the youngest one, the mother. The two prophets are never drawn: only a round, shapeless light (Nur)
_B=[ # tunic, cloak, scale, hat, hat colour, belt
 ('#efe0c0','#7a3f2a',1.10,'wrap','#d8c39a','#3a2a1e'),('#e9d8b8','#3e5a72',1.04,'tail','#a5452f','#6b4527'),('#f1e4c8','#6d7a3c',1.07,'wrap','#c98a4a','#5a3a22'),
 ('#e6d2ae','#8a5a86',1.00,'cap','#4a2f4c','#7a4c2c'),('#f3e6cc','#b9792f',1.03,'tail','#3f6a72','#4a2f1c'),('#ead9ba','#4a4f63',.98,'wrap','#b5583f','#8a6238'),
 ('#f0e2c6','#a8573f',1.01,'cap','#5a3422','#3a2a1e'),('#e8d6b2','#3f7466',.95,'tail','#d9a441','#6b4527'),('#f2e5ca','#93703f',.97,'wrap','#7f9a6a','#5a3a22'),
 ('#ecdcbc','#5c3f6e',.92,'cap','#c98a2e','#7a4c2c'),('#f8ecd6','#4f93b0',.74,'tail','#e0a03c','#a5452f')]
BRO=[dict(tunic=a,cloak=b,s=s,hat=h,hatc=c,belt=e,seed=80+i,**(dict(hat2='#e2c27a') if h=='cap' else {})) for i,(a,b,s,h,c,e) in enumerate(_B)]
MOTH=dict(tunic='#fbf1e2',cloak='#7d3450',s=.99,hat='cap',hatc='#c98a94',hat2='#c98a94',belt='#d9a441',seed=95)
def trim(o,d,lines,col='#d8a63e'):
    # embroidered gold lines ; d = distance of every vertex from the edge of the cloth
    m=o.data.materials[0].copy();o.data.materials[0]=m;t=m.node_tree;b=next(n for n in t.nodes if n.type=='BSDF_PRINCIPLED');a=o.data.attributes.new('edge','FLOAT','POINT');a.data.foreach_set('value',np.asarray(d,'f4'))
    at=N(t,'ShaderNodeAttribute',attribute_name='edge');acc=None
    for x,w in lines:
        c=N(t,'ShaderNodeMath',operation='COMPARE');c.inputs[1].default_value=x;c.inputs[2].default_value=w;t.links.new(at.outputs['Fac'],c.inputs[0])
        if acc is None: acc=c
        else: q=N(t,'ShaderNodeMath',operation='MAXIMUM');t.links.new(acc.outputs[0],q.inputs[0]);t.links.new(c.outputs[0],q.inputs[1]);acc=q
    mx=N(t,'ShaderNodeMix',data_type='RGBA');src=b.inputs['Base Color'].links[0].from_socket;t.links.new(acc.outputs[0],mx.inputs[0]);t.links.new(src,mx.inputs[6]);mx.inputs[7].default_value=lin(col)+[1];t.links.new(mx.outputs[2],b.inputs['Base Color'])
    r=N(t,'ShaderNodeMapRange');r.inputs[3].default_value=.88;r.inputs[4].default_value=.42;t.links.new(acc.outputs[0],r.inputs[0]);t.links.new(r.outputs[0],b.inputs['Roughness']);k=N(t,'ShaderNodeMath',operation='MULTIPLY');k.inputs[1].default_value=.45;t.links.new(acc.outputs[0],k.inputs[0]);t.links.new(k.outputs[0],b.inputs['Metallic'])
def BLP(q):
    a=np.tile(np.arange(56)/56*6.2832,11);k=np.repeat(np.arange(11)/10,56);return np.asarray(surf(q*.47+.100*k*np.cos(a),-.38+.062*k*np.sin(a),1.003-.004*(k>.95)),float).reshape(-1,3)
class Mother(Act):
    # a properly wrapped scarf: snug round the face, forehead, ears, chin and neck covered, soft folds over shoulders and chest
    def __init__(s,*a,**k):
        super().__init__(MOTH,*a,**k);h=s.h
        for o in list(h.children):
            if o.name.startswith(('band','st')): bpy.data.objects.remove(o)
        fo=lambda x,y,z:(np.sqrt((x/.222)**2+((z+.028)/np.where(z>-.028,.205,.190))**2)-1)*.19
        he=lambda x,y,z:z+.615-.20*np.clip(np.abs(x)-.03,0,1)+.50*np.clip(y+.02,0,1)
        def fn(P):
            x,y,z=P[...,0],P[...,1],P[...,2];cl=np.clip
            d=ell(P,(0,.012,.012),(.328,.306,.300))
            d=smin(d,cap(P,(0,.0,-.18),(0,.0,-.33),.205,.205),.10)
            B=np.stack([x*.86,y,z],-1);d=smin(d,cap(B,(0,.050,.02),(0,.060,-.40),.262,.232),.08);d=smin(d,cap(B,(0,.060,-.40),(0,.075,-.90),.232,.262),.08)
            Q=np.stack([x*.665,y*.97,z],-1);d=smin(d,cap(Q,(0,.005,-.33),(0,-.005,-.50),.165,.238),.07)
            low=cl((-.22-z)/.06,0,1)*cl((.10-y)/.16,0,1);bk=cl((y+.02)/.12,0,1);an=np.arctan2(x,-y);u=z+.10*np.cos(an-.5)
            for c,w,m in((-.275,.016,.013),(-.325,.018,.015),(-.385,.022,.013)): d=d-low*m*np.exp(-((u-c-.045)/w)**2)
            d=d-.010*cl((-.40-z)/.12,0,1)*(np.sin(an*8+.6)+.45*np.sin(an*15+2.))-.008*bk*cl((.02-z)/.45,0,1)*np.sin(x*44+1.5*np.sin(z*5)+.8)
            f=fo(x,y,z);f=smax(f,y+.02,.02)
            d=smax(d,-f,.022)
            return smax(d,-he(x,y,z),.016)
        v,f=iso(fn,(-.52,-.40,-.92),(.52,.44,.36),215);v=v.astype(float);o=poly('scarf',v,f,cloth('#d9a3a6',1.5),par=h);q=o.modifiers.new('s','SMOOTH');q.factor=.5;q.iterations=3
        x,y,z=v.T;dh=he(x,y,z);df=np.where(y<-.02,fo(x,y,z),9.);trim(o,np.where(df<.05,df+.004,dh),((.024,.006),(.042,.0022)))
        bl=matte('#f0b3a6',.7,.3)
        for q in(-1,1): poly('blush',BLP(q),np.array([(i*56+j,(i+1)*56+j,(i+1)*56+(j+1)%56,i*56+(j+1)%56) for i in range(10) for j in range(56)]),bl,par=h)
        for o in s.g.children:
            if o.name.startswith(('cloak','tunic')):
                n=len(o.data.vertices);c=np.empty(n*3,'f4');o.data.vertices.foreach_get('co',c);z=c.reshape(-1,3)[:,2];d=z-z.min()
                if o.name[0]=='c': na=n//150;j=np.arange(n)%na;d=np.minimum(d,np.minimum(j,na-1-j)*.0062)
                trim(o,d,((.030,.009),(.056,.003)) if o.name[0]=='c' else ((.050,.006),(.070,.0025)))
class Nur:
    # round soft light without any outline or shape
    def __init__(s,loc,r=.8,col=(1,.86,.58),e=1.,k=40.):
        m,t,b=nt('nur');tc=N(t,'ShaderNodeTexCoord');L=N(t,'ShaderNodeVectorMath',operation='LENGTH');t.links.new(tc.outputs['Object'],L.inputs[0]);q=N(t,'ShaderNodeMapRange',interpolation_type='SMOOTHERSTEP');q.inputs[1].default_value=1.;q.inputs[2].default_value=0.;t.links.new(L.outputs['Value'],q.inputs[0])
        p=N(t,'ShaderNodeMath',operation='POWER');p.inputs[1].default_value=2.6;t.links.new(q.outputs[0],p.inputs[0]);oi=N(t,'ShaderNodeObjectInfo');u=N(t,'ShaderNodeMath',operation='MULTIPLY');t.links.new(p.outputs[0],u.inputs[0]);t.links.new(oi.outputs['Alpha'],u.inputs[1]);v=N(t,'ShaderNodeMath',operation='MULTIPLY');v.inputs[1].default_value=e*1.15;t.links.new(u.outputs[0],v.inputs[0])
        em=N(t,'ShaderNodeEmission');em.inputs[0].default_value=[col[0],col[1]**2.2,col[2]**2.6,1];t.links.new(v.outputs[0],em.inputs[1]);tr=N(t,'ShaderNodeBsdfTransparent');ad=N(t,'ShaderNodeAddShader');t.links.new(em.outputs[0],ad.inputs[0]);t.links.new(tr.outputs[0],ad.inputs[1]);t.links.new(ad.outputs[0],next(x for x in t.nodes if x.type=='OUTPUT_MATERIAL').inputs[0])
        s.o=poly('nur',np.array([(-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0)],float),[(0,1,2,3)],m);s.o.visible_shadow=False;s.o.visible_diffuse=False;s.L=Lt('POINT',loc,(0,0,0),k,col,.35);s.k=k;s.loc=Vector(loc);s.r=r*1.45;DUSTS.append(Lite());DUSTS[-1].o=[s.o]
    def at(s,t,loc=None,a=1.,r=None):
        p=Vector(loc) if loc is not None else s.loc;p=p+Vector((0,0,.02*math.sin(t*1.3)));s.o.location=p;s.L.location=p;b=a*(.94+.06*math.sin(t*1.9));s.o.scale=((r*1.45 if r else s.r)*(1+.03*math.sin(t*1.5)),)*3;s.o.color=(1,1,1,b);s.L.data.energy=s.k*b
def line(n=11): return [Act(BRO[i]) for i in range(n)]
