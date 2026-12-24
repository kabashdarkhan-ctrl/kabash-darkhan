# the family of episode 3: ten elder brothers, the youngest one, the mother. The two prophets are never drawn: only a round, shapeless light (Nur)
_B=[ # tunic, cloak, scale, hat, hat colour, belt
 ('#efe0c0','#7a3f2a',1.10,'wrap','#d8c39a','#3a2a1e'),('#e9d8b8','#3e5a72',1.04,'tail','#a5452f','#6b4527'),('#f1e4c8','#6d7a3c',1.07,'wrap','#c98a4a','#5a3a22'),
 ('#e6d2ae','#8a5a86',1.00,'cap','#4a2f4c','#7a4c2c'),('#f3e6cc','#b9792f',1.03,'tail','#3f6a72','#4a2f1c'),('#ead9ba','#4a4f63',.98,'wrap','#b5583f','#8a6238'),
 ('#f0e2c6','#a8573f',1.01,'cap','#5a3422','#3a2a1e'),('#e8d6b2','#3f7466',.95,'tail','#d9a441','#6b4527'),('#f2e5ca','#93703f',.97,'wrap','#7f9a6a','#5a3a22'),
 ('#ecdcbc','#5c3f6e',.92,'cap','#c98a2e','#7a4c2c'),('#f8ecd6','#4f93b0',.74,'tail','#e0a03c','#a5452f')]
BRO=[dict(tunic=a,cloak=b,s=s,hat=h,hatc=c,belt=e,seed=80+i,**(dict(hat2='#e2c27a') if h=='cap' else {})) for i,(a,b,s,h,c,e) in enumerate(_B)]
MOTH=dict(tunic='#f4e3cf',cloak='#8c4660',s=.99,hat='cap',hatc='#c98a94',hat2='#c98a94',belt='#d9a441',seed=95)
class Mother(Act):
    # a long veil frames the open face and falls over the shoulders
    def __init__(s,*a,**k):
        super().__init__(MOTH,*a,**k);m=cloth('#c98a94',1.5);h=s.h
        def gap(z):
            u=(z+.30)/.55
            return .02 if z<-.30 else .02+1.03*math.sin(min(1,max(0,u))*3.1416)**.55 if z<.25 else .02
        lathe('veil',[(-.56,.300,.95),(-.44,.285,.95),(-.31,.262,1.),(-.20,.290,.98),(-.05,.322,.95),(.10,.318,.95),(.20,.262,.96),(.27,.150,1.),(.30,.02,1.)],m,fold=lambda t,a,z:.030*np.sin(a*9+1.)*np.clip((-.18-z)/.3,0,1)+.012*np.sin(a*5+z*9),gap=gap,par=h,nz=90,na=170,thick=.012)
        e=cloth('#e6c07a',2.);c=[]
        for q in np.linspace(0,1,60): z=-.29+.53*q;g=gap(z);r=np.interp(z,[-.31,-.20,-.05,.10,.20,.27],[.262,.290,.322,.318,.262,.150])*1.02;c.append((r*math.sin(g),-r*.96*math.cos(g),z))
        for q in(-1,1): tube('hem',[(x*q,y,z) for x,y,z in c],[.007,.007],e,h,0,0,na=8,n=70)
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
