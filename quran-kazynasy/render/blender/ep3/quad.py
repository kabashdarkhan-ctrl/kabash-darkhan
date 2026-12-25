# camel and cow, second design: one continuous skin over a skeleton, so joints bend smoothly and every hoof stays planted. exec'd after kit3
def s01(x): x=np.clip(x,0,1);return x*x*(3-2*x)
def rot2(v,a): c,s_=math.cos(a),math.sin(a);return np.array([v[0]*c-v[1]*s_,v[0]*s_+v[1]*c])
def chain(P,pts,rad,k=.05,n=14):
    from scipy.interpolate import CubicSpline as CS
    u=np.linspace(0,1,len(pts));C=CS(u,np.array(pts,float))(np.linspace(0,1,n));R=np.interp(np.linspace(0,1,n),u,rad);d=None
    for i in range(n-1): q=cap(P,C[i],C[i+1],R[i],R[i+1]);d=q if d is None else np.minimum(d,q)
    return d
def furmat(bump=.35):
    m=matte('#ffffff',.88,.10,bump);t=m.node_tree;b=next(n for n in t.nodes if n.type=='BSDF_PRINCIPLED');a=N(t,'ShaderNodeAttribute',attribute_name='Col');c=N(t,'ShaderNodeTexCoord');mp_=N(t,'ShaderNodeMapping');mp_.inputs['Scale'].default_value=(1,1,.28);no=N(t,'ShaderNodeTexNoise',_Scale=42,_Detail=5);t.links.new(c.outputs['Object'],mp_.inputs[0]);t.links.new(mp_.outputs[0],no.inputs['Vector'])
    r=N(t,'ShaderNodeValToRGB');r.color_ramp.elements[0].position=.3;r.color_ramp.elements[1].position=.7;r.color_ramp.elements[0].color=(.76,.74,.72,1);r.color_ramp.elements[1].color=(1.08,1.08,1.08,1);t.links.new(no.outputs[0],r.inputs[0]);mx=N(t,'ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY');mx.inputs[0].default_value=1
    q=[i for i in mx.inputs if i.type=='RGBA'];t.links.new(a.outputs['Color'],q[0]);t.links.new(r.outputs[0],q[1]);t.links.new([o for o in mx.outputs if o.type=='RGBA'][0],b.inputs['Base Color'])
    bp=N(t,'ShaderNodeBump',_Strength=.55,_Distance=.012);t.links.new(no.outputs[0],bp.inputs['Height']);t.links.new(bp.outputs[0],b.inputs['Normal']);b.inputs['Sheen Weight'].default_value=.18;b.inputs['Sheen Roughness'].default_value=.5;return m
def march(fn,c,d,off=.0,R=1.2):
    u=np.linspace(.0,R,400)[:,None];P=np.array(c,float)+u*np.array(d,float);v=fn(P.astype('f4'))-off;i=np.flatnonzero((v[:-1]<0)&(v[1:]>=0));return P[i[0]+1] if len(i) else P[0]
def ringon(fn,c,u,v,off,n=40,a0=0.,a1=6.2832): u,v=np.array(u,float),np.array(v,float);return [tuple(march(fn,c,math.cos(a)*u+math.sin(a)*v,off)) for a in np.linspace(a0,a1,n)]
CAM=dict(front=((-.50,1.36),(-.535,.70),(-.53,.12)),hind=((.52,1.42),(.40,1.05),(.70,.66),(.62,.12)),x=(.205,.195),neck=(-.74,1.48),head=(-1.38,2.08),tail=(.80,1.66),free=.98,ny=(-.62,-1.16),hz=(1.90,2.10))
COW=dict(front=((-.48,1.02),(-.51,.50),(-.50,.12)),hind=((.60,1.12),(.44,.80),(.72,.52),(.65,.12)),x=(.195,.185),neck=(-.66,1.16),head=(-1.10,1.38),tail=(.90,1.30),free=.50,ny=(-.58,-1.0),hz=None)
def yz(p,x=0.): return (x,p[0],p[1])
def camelsdf():
    a=CAM;xf,xh=a['x'];(S,K,F),(H,T,J,G)=a['front'],a['hind']
    def torso(P):
        P=P*np.array([1,1,1],'f4');X=np.abs(P[...,0:1]);Q=np.concatenate([X,P[...,1:]],-1)
        d=smin(ell(P,(0,-.26,1.50),(.345,.54,.42)),ell(P,(0,.30,1.59),(.30,.50,.33)),.16);d=smin(d,ell(P,(0,.58,1.54),(.27,.30,.32)),.12)
        d=smin(d,ell(P,(0,.10,1.93),(.165,.35,.37)),.24);return d+.007*noise3(P*np.array([1,1,.4],'f4'),.11,5,2)*np.clip((P[...,2]-1.9)*4,0,1)
    def hd0(Q):
        P=Q;d=smin(ell(P,(0,-1.42,2.165),(.108,.155,.112)),cap(P,(0,-1.49,2.150),(0,-1.745,2.070),.086,.060),.06);d=smin(d,cap(P,(0,-1.42,2.085),(0,-1.70,2.012),.068,.036),.04)
        d=smin(d,ell(P,(.030,-1.785,2.055),(.043,.062,.047)),.022);d=smin(d,ell(P,(0,-1.735,1.992),(.043,.062,.026)),.018)
        d=smin(d,ell(P,(.070,-1.488,2.232),(.036,.070,.024)),.03);d=smin(d,ell(P,(.068,-1.50,2.198),(.040,.056,.048)),.02)
        d=smin(d,ell(P,(0,-1.335,2.265),(.070,.105,.058))+.012*noise3(P*np.array([1,1,.5],'f4'),.05,3,2),.03)
        d=smax(d,-ell(P,(.040,-1.838,2.078),(.009,.020,.010)),.008);d=smax(d,-ell(P,(0,-1.86,2.05),(.0045,.05,.05)),.008)
        zm=2.018+.02*np.clip(-(P[...,1]+1.72)*6,-1,1);g=np.maximum(np.abs(P[...,2]-zm)-.0035,np.maximum(P[...,1]+1.575,-.02));return smax(d,-np.maximum(g,-d-.012),.006)
    c=np.array([0,-1.40,2.08],'f4')
    def head(Q): return hd0((Q-c)/1.2+c)*1.2
    def neck(P):
        Q=P*np.array([1.15,1,1],'f4');d=chain(Q,[(0,-.62,1.56),(0,-.94,1.38),(0,-1.20,1.45),(0,-1.36,1.74),(0,-1.40,2.08)],[.27,.185,.150,.118,.098])
        b=chain(P*np.array([1.5,1,1],'f4'),[(0,-.78,1.22),(0,-1.04,1.20),(0,-1.31,1.32),(0,-1.47,1.62),(0,-1.49,1.90)],[.06,.075,.075,.055,.02])+.028*noise3(P*np.array([1,1,.32],'f4'),.075,9,2);return smin(d,b,.05)
    def legs(Q):
        d=smin(cap(Q,yz(S,xf),yz(K,xf),.120,.064),ell(Q,yz(K,xf),(.072,.078,.090)),.04);d=smin(d,cap(Q,yz(K,xf),yz(F,xf),.056,.042),.03)
        e=smin(cap(Q,yz(H,xh),yz(T,xh),.165,.125),cap(Q,yz(T,xh),yz(J,xh),.115,.054),.07);e=smin(e,ell(Q,(xh,J[0]+.012,J[1]+.01),(.050,.062,.078)),.03);e=smin(e,cap(Q,yz(J,xh),yz(G,xh),.050,.041),.03);d=np.minimum(d,e)
        for (y,z),x in((F,xf),(G,xh)):
            d=smin(d,ell(Q,(x,y,z),(.052,.056,.055)),.03);f=ell(Q,(x,y-.045,.035),(.104,.140,.066));f=smax(f,-ell(Q,(x,y-.20,.05),(.010,.09,.09)),.018);d=smin(d,f,.045)
        return d
    def full(P):
        Q=P.copy();Q[...,0]=np.abs(P[...,0]);d=torso(P);d=smin(d,ell(Q,(.19,-.50,1.42),(.135,.22,.34)),.10);d=smin(d,ell(Q,(.17,.55,1.36),(.135,.25,.34)),.10);d=smin(d,ell(P,(0,-.50,1.09),(.10,.13,.08)),.06)
        d=smin(d,legs(Q),.07);d=smin(d,neck(P),.10);d=smin(d,head(Q),.05);return smax(d,-P[...,2]+.004,.01)
    def col(P):
        L=lambda h:np.array(lin(h));Q=P.copy();Q[:,0]=np.abs(P[:,0]);c0=(Q-c)/1.2+c;y,z=P[:,1],P[:,2];C=np.tile(L('#c8965a'),(len(P),1));mix=lambda C,h,w:C+(L(h)-C)*np.clip(w,0,1)[:,None]
        nz=noise3(P.astype('f4'),.35,4,3);C=mix(C,'#dcb985',s01((1.40-z)/.35)*s01((z-.86)/.25)*.8+.18*nz);C=mix(C,'#dcb985',s01((.62-z)/.4)*.55);C=mix(C,'#8d5c30',s01((z-2.0)/.3)*(y>-.6)*.85)
        b=chain(P*np.array([1.5,1,1]),[(0,-.78,1.22),(0,-1.04,1.20),(0,-1.31,1.32),(0,-1.47,1.62),(0,-1.49,1.90)],[.06,.075,.075,.055,.02]);C=mix(C,'#875628',s01((.035-b)/.06)*.85)
        C=mix(C,'#8d5c30',s01((.05-ell(c0,(0,-1.335,2.275),(.07,.10,.05)))/.05)*.8);C=mix(C,'#e2c294',s01((-c0[:,1]-1.62)/.12)*(z>1.8)*.75);g=lambda p,r,w:s01((w-ell(c0,p,r))/w)
        C=mix(C,'#3a241a',g((.040,-1.842,2.080),(.010,.020,.012),.012));zm=2.018+.02*np.clip(-(c0[:,1]+1.72)*6,-1,1);C=mix(C,'#5a3524',s01((.011-np.abs(c0[:,2]-zm))/.007)*(c0[:,1]<-1.60)*(z>1.8)*.9);C=mix(C,'#53341f',g((.100,-1.505,2.198),(.022,.040,.034),.018)*.9)
        for (yy,zz) in(K,): C=mix(C,'#9c6d3e',s01((.10-np.hypot(y-yy+.05,z-zz))/.07)*.7)
        C=mix(C,'#6d4a2c',s01((.045-z)/.03)*.8);C=mix(C,'#5a4030',s01((.05-ell(P,(0,-.50,1.06),(.09,.12,.05)))/.04)*.7)
        for yy in(F[0],G[0]):
            for x in(xf,): 
                for q in(-1,1): C=mix(C,'#3f2c20',s01((.028-np.linalg.norm(Q-np.array([x+q*.045,yy-.172,.045]),axis=1))/.012))
        return C
    return torso,full,col,head
def cowsdf(fat,colr):
    a=COW;xf,xh=a['x'];(S,K,F),(H,T,J,G)=a['front'],a['hind'];lean=fat<.9;q=.70 if lean else 1.06;lg=.80 if lean else 1.;w=.78 if lean else 1.
    def torso(P):
        Q=P.copy();Q[...,0]=np.abs(P[...,0]);d=smin(ell(P,(0,-.24,1.06),(.385*q,.56,.42*(q if not lean else .86))),ell(P,(0,.20,1.00 if not lean else 1.12),((.45 if not lean else .28),.52,.41*(q if not lean else .70))),.16)
        d=smin(d,ell(P,(0,.62,1.14),(.30*(.78 if lean else 1.04),.29,.29)),.12);d=smin(d,cap(P,(0,-.50,1.33),(0,.80,1.32),.10*w,.09*w),.10)
        if lean:
            d=d+.0065*np.cos((P[...,1]+.12*P[...,2])*52)*s01(1.6-np.abs(P[...,1]+.12)/.26)*np.clip(np.abs(P[...,0])*7-.4,0,1)*s01((1.36-P[...,2])/.1);d=smin(d,cap(P,(0,-.55,1.415),(0,.78,1.405),.026,.026),.04)
            d=smin(d,ell(Q,(.165,.50,1.355),(.055,.085,.045)),.05);d=smin(d,ell(Q,(.10,.84,1.27),(.045,.06,.045)),.04)
        return d
    def hd0(P):
        k=.90 if lean else 1.;Q=P*np.array([1/k,1,1],'f4')
        d=smin(ell(Q,(0,-1.16,1.40),(.150,.165,.150)),cap(Q,(0,-1.22,1.355),(0,-1.44,1.180),.118,.084),.07);d=smin(d,cap(Q,(0,-1.14,1.27),(0,-1.40,1.115),.098,.058),.04);d=smin(d,ell(Q,(0,-1.475,1.150),(.110,.082,.080)),.035)
        d=smin(d,ell(Q,(0,-1.10,1.535),(.085,.085,.050))+.012*noise3(P*np.array([1,.5,1],'f4'),.045,3,2),.04);d=smin(d,ell(Q,(.105,-1.232,1.432),(.045,.062,.050)),.03)
        d=smax(d,-ell(Q,(.055,-1.553,1.176),(.018,.018,.012)),.010);g=np.maximum(np.abs(P[...,2]-(1.112+.10*np.clip(P[...,1]+1.50,0,1)))-.003,P[...,1]+1.36);return smax(d,-np.maximum(g,-d-.012),.006)
    c=np.array([0,-1.10,1.36],'f4');kk=1.10
    def head(Q): return hd0((Q-c)/kk+c)*kk
    def neck(P):
        d=chain(P*np.array([1.25,1,1],'f4'),[(0,-.52,1.14),(0,-.80,1.19),(0,-1.06,1.34)],[.33*(.80 if lean else 1),.25*(.72 if lean else 1),.165*w]);b=ell(P,(0,-.76,.90 if not lean else .94),(.045,.20,.20))+.010*noise3(P*np.array([1,1,.3],'f4'),.10,3,2);b=smin(b,ell(P,(0,-.98,1.08),(.035,.13,.14)),.06);return smin(d,b,.07)
    def legs(Q):
        d=smin(cap(Q,yz(S,xf),yz(K,xf),.130*lg,.068*lg),ell(Q,yz(K,xf),(.066,.072,.080)),.035);d=smin(d,cap(Q,yz(K,xf),yz(F,xf),.052*lg,.044*lg),.03)
        e=smin(cap(Q,yz(H,xh),yz(T,xh),.175*lg,.130*lg),cap(Q,yz(T,xh),yz(J,xh),.118*lg,.054*lg),.07);e=smin(e,ell(Q,(xh,J[0]+.012,J[1]+.005),(.045,.058,.070)),.03);e=smin(e,cap(Q,yz(J,xh),yz(G,xh),.049*lg,.044*lg),.03);d=np.minimum(d,e)
        for (y,z),x in((F,xf),(G,xh)):
            d=smin(d,ell(Q,(x,y,z+.01),(.053,.056,.050)),.025);f=smax(cap(Q,(x,y-.012,.10),(x,y-.040,-.02),.050,.088),Q[...,2]-.092,.012);f=smax(f,-ell(Q,(x,y-.13,.03),(.008,.07,.09)),.012);d=smin(d,f,.012)
        return d
    def full(P):
        Q=P.copy();Q[...,0]=np.abs(P[...,0]);d=torso(P);d=smin(d,ell(Q,(.19*w,-.46,1.06),(.125*w,.21,.30)),.09);d=smin(d,ell(Q,(.17*w,.60,1.04),(.140*w,.25,.32)),.09)
        d=smin(d,legs(Q),.07);d=smin(d,neck(P),.09);d=smin(d,head(Q),.05);return smax(d,-P[...,2]+.004,.01)
    def col(P):
        L=lambda h:np.array(lin(h));Q=P.copy();Q[:,0]=np.abs(P[:,0]);c0=(Q-c)/kk+c;y,z=P[:,1],P[:,2];C=np.tile(L(colr),(len(P),1));mix=lambda C,h,w:C+(L(h)-C)*np.clip(w,0,1)[:,None];nz=noise3(P.astype('f4'),.38,4,3);C=C*(1+.16*nz[:,None])
        lt='#f3e6d2' if not lean else '#b9a58c';C=mix(C,lt,s01((.86 if not lean else .92)*1.-z+.10*nz)*0+s01(((.78 if not lean else .95)-z+.12*nz)/.10)*s01((.40-np.abs(y-.02))/.10)*(z>.52)*(.95 if not lean else .6))
        if not lean: C=mix(C,lt,s01((.36-z+.07*nz)/.03));C=mix(C,lt,s01((.045+.02*nz-Q[:,0])/.02)*s01((-y-1.10)/.06)*(z>1.14))
        else: C=mix(C,'#5d4d40',s01((.45-z)/.35)*.6);C=mix(C,'#5d4d40',s01((-y-1.0)/.25)*.35);C=mix(C,'#5f5044',s01((z-1.36)/.05)*(y>-.8)*.5)
        mz=s01((.022-ell(c0,(0,-1.500,1.150),(.108,.070,.072)))/.03);C=mix(C,'#d9a08e' if not lean else '#6b5148',mz);C=mix(C,'#3b241d',s01((.012-ell(c0,(.055,-1.556,1.176),(.018,.018,.012)))/.012));C=mix(C,'#5b352b',s01((.010-np.abs(c0[:,2]-(1.112+.10*np.clip(c0[:,1]+1.50,0,1))))/.007)*(c0[:,1]<-1.37)*.85)
        C=mix(C,'#3d281e',s01((.020-ell(c0,(.140,-1.238,1.432),(.020,.044,.034)))/.02)*.85);C=mix(C,'#33261f',s01((.098-z)/.012));C=mix(C,'#7c4322' if not lean else '#54463b',s01((.03-ell(c0,(0,-1.10,1.55),(.085,.085,.045)))/.04)*.7);return C
    return torso,full,col,head
class Quad:
    def __init__(s,kind='camel',sc=1.,col=None,fat=1.,load=1,src=None,rug='#a5342c',res=1.):
        s.kind=kind;s.sc=sc;s.ph=random.random()*6.3
        if src is not None:
            mp={};s.sk=src.sk;s.A=src.A;s.H=src.H;s.g=deep(src.g,None,mp);f=lambda o:mp[o.name];s.b,s.n,s.h,s.tl=[f(o) for o in(src.b,src.n,src.h,src.tl)];s.e=[f(o) for o in src.e];s.M=[f(o) for o in src.M]
            for o in s.M: o.data=o.data.copy()
            return
        cm=kind=='camel';A=s.A=CAM if cm else COW;s.H=A['front'][0][1];s.g=empty();s.b=empty((0,0,0),s.g);torso,full,colf,headf=camelsdf() if cm else cowsdf(fat,col or '#a9683c');fm=furmat();s.M=[];s.sk=[];bx=(((-.62,-1.72,-.02),(.62,1.05,2.42)),((-.32,-2.10,1.86),(.32,-1.10,2.52))) if cm else (((-.62,-1.28,-.02),(.62,1.10,1.75)),((-.32,-1.78,.92),(.32,-1.14,1.75)))
        for q,(lo,hi) in enumerate(bx):
            v,fc=iso(full,lo,hi,int((210 if q==0 else 125)*res))
            if cm and q==0: bad=(v[:,1]<-1.13)&(v[:,2]>1.885)
            elif cm: bad=np.zeros(len(v),bool)
            elif q==0: bad=(v[:,1]<-1.165)&(v[:,2]>.95)
            else: bad=np.zeros(len(v),bool)
            fc=fc[~bad[fc].any(1)];us=np.unique(fc);ix=np.full(len(v),-1);ix[us]=np.arange(len(us));v=v[us];fc=ix[fc];C=np.clip(colf(v.astype('f4')),0.002,1);o=poly('qskin',v,fc,fm,C,par=s.g);s.M.append(o);s.sk.append(s.skin(v.astype('f8')))
        dk=plain('#33231a',.6,20,.2);ge=plain('#1a0e08',.12,20,.0,.1,.0);gl=glint();ny,nz=A['neck'];hy,hz=A['head'];s.n=empty((0,ny,nz),s.b);s.h=empty((0,hy-ny,hz-nz),s.n);s.e=[];T=lambda p,sc_,c:tuple((np.array(p)-np.array(c))*sc_+np.array(c)-np.array((0,hy,hz)));pal=matte('#d8a58f',.85,.1,.2)
        em=matte(col or ('#bd8a50' if cm else '#a9683c'),.85,.1,.3)
        for q in(-1,1):
            if cm:
                p=T((q*.106,-1.508,2.196),1.2,(0,-1.40,2.08));s.e.append(ball(p,.043,ge,(.62,1.,.95),s.h));ball((p[0]+q*.026,p[1]-.012,p[2]+.018),.0085,gl,(.6,1,1),s.h);L_=[T((q*(.108+.010*math.sin(a*1.)),-1.508+.046*math.cos(a),2.196+.036*math.sin(a)),1.2,(0,-1.40,2.08)) for a in np.linspace(-.1,3.24,12)];tube('lid',L_,[.010,.019,.010],em,s.h,0,0,na=10,n=26)
                for a in(.8,1.2,1.6,2.0): b0=np.array(T((q*.118,-1.508+.046*math.cos(a),2.196+.036*math.sin(a)),1.2,(0,-1.40,2.08)));tube('lash',[tuple(b0),tuple(b0+np.array([q*.013,.007*math.cos(a),.004])),tuple(b0+np.array([q*.025,.013*math.cos(a),.013]))],[.0035,.001],dk,s.h,0,0,na=6,n=8)
                e=empty(T((q*.080,-1.325,2.235),1.2,(0,-1.40,2.08)),s.h);e.rotation_euler=(.35,q*.75,0);v,fc=iso(lambda P:smax(ell(P,(0,0,.055),(.036,.026,.072)),-ell(P,(0,-.026,.060),(.021,.017,.050)),.01),(-.08,-.08,-.04),(.08,.08,.15),46);poly('qear',v,fc,em,par=e)
            else:
                k=.90 if fat<.9 else 1.;p=T((q*.146*k,-1.238,1.432),1.10,(0,-1.10,1.36));s.e.append(ball(p,.044,ge,(.62,1.,.95),s.h));ball((p[0]+q*.026,p[1]-.012,p[2]+.018),.0085,gl,(.6,1,1),s.h);L_=[T((q*(.147*k+.006*math.sin(a)),-1.238+.048*math.cos(a),1.432+.036*math.sin(a)),1.10,(0,-1.10,1.36)) for a in np.linspace(-.1,3.24,12)];tube('lid',L_,[.010,.018,.010],em,s.h,0,0,na=10,n=26)
                e=empty(T((q*.125*k,-1.085,1.435),1.10,(0,-1.10,1.36)),s.h);e.rotation_euler=(-.15,q*.28,q*.25);v,fc=iso(lambda P:smax(ell(P,(q*.125,0,0),(.125,.028,.060)),-ell(P,(q*.135,-.030,0),(.085,.020,.036)),.01),(-.28,-.1,-.1),(.28,.1,.1),70);poly('qear',v,fc,em,par=e)
                hm=plain('#e2cfac',.42,14,.15,.18);tube('qhorn',[T((q*.080,-1.09,1.52),1.10,(0,-1.10,1.36)),T((q*.165,-1.09,1.565),1.10,(0,-1.10,1.36)),T((q*.225,-1.12,1.645),1.10,(0,-1.10,1.36)),T((q*.205,-1.15,1.750),1.10,(0,-1.10,1.36))],[.036,.031,.021,.005],hm,s.h,.02,0,na=18,n=34);tube('qhtip',[T((q*.2235,-1.128,1.675),1.10,(0,-1.10,1.36)),T((q*.217,-1.139,1.715),1.10,(0,-1.10,1.36)),T((q*.205,-1.150,1.753),1.10,(0,-1.10,1.36))],[.0185,.013,.004],dk,s.h,0,0,na=14,n=14)
        ty,tz=A['tail'];s.tl=empty((0,ty,tz),s.b);L_=.62 if cm else .84;tube('qtail',[(0,-.07,.03),(0,.055,-.07),(0,.075,-L_*.55),(0,.055,-L_)],[.044,.032,.020,.014] if cm else [.040,.028,.020,.015],em,s.tl,0,0,na=14,n=26)
        v,fc=iso(lambda P:ell(P,(0,0,0),(.040,.040,.125))+.016*noise3(P*np.array([1,1,.25],'f4'),.035,3,2),(-.1,-.1,-.2),(.1,.1,.2),50);poly('qtuft',v,fc,plain('#5a3a22' if cm else '#4a3426',.8,30,.4),par=s.tl).location=(0,.053,-L_-.08)
        if cm:
            hs=lambda P:(lambda Q:headf(Q))(np.concatenate([np.abs(P[...,0:1]),P[...,1:]],-1));rd=plain(rug,.8,30,.3);gd=plain('#d9a441',.5,20,.2);cc=(0,-1.40,2.08);W=lambda p:tuple((np.array(p)-np.array(cc))*1.2+np.array(cc))
            HO=np.array((0,hy,hz));R_=[np.array(p)-HO for p in ringon(hs,W((0,-1.625,2.075)),(1,0,0),(0,-.25,.97),.010)];tube('hal',R_,[.011,.011],rd,s.h,0,0,na=10,n=90)
            for q in(-1,1): tube('hal',[np.array(march(hs,W((0,y,z)),(q,0,0),.009))-HO for y,z in((-1.625,2.09),(-1.56,2.098),(-1.48,2.110),(-1.40,2.13),(-1.36,2.16))],[.010,.010],rd,s.h,0,0,na=10,n=40);ball(np.array(march(hs,W((0,-1.625,2.09)),(q,0,0),.010))-HO,.017,gd,(.6,1,1),s.h)
        if cm and load:
            y0,y1,zb=-.46,.60,1.42;fn=lambda P:smax(smax(smax(np.abs(torso(P)-.034)-.020-.006*noise3(P,.12,3,2),y0-P[...,1],.02),P[...,1]-y1,.02),zb-P[...,2],.02);v,fc=iso(fn,(-.6,-.7,1.3),(.6,.8,2.5),130);L=lambda h:np.array(lin(h));C=np.tile(L(rug),(len(v),1));e_=np.minimum(np.minimum(v[:,1]-y0,y1-v[:,1]),v[:,2]-zb);C[(e_>.035)&(e_<.075)]=L('#e0b04c');C[(e_>.10)&(e_<.118)]=L('#e8d9b8')
            u=((v[:,1]+.02)/.15);w=((v[:,2]-1.62)/.13);dm=np.abs(u-np.round(u))+np.abs(w);C[(dm<.42)&(e_>.13)]=L('#e8d9b8');C[(dm<.27)&(e_>.13)]=L('#27606e');rm=furmat();poly('qrug',v,fc,rm,C,par=s.b)
            VV=[];FF=[]
            for q in(-1,1):
                for y in np.arange(y0+.03,y1-.01,.042):
                    p=march(torso,(0,y,zb+.03),(q,0,0),.036);n0=len(VV);VV+=[(p[0]+r*math.cos(a),p[1]+r*math.sin(a),z) for z,r in((zb+.02,.010),(zb-.02,.013),(zb-.085,.016),(zb-.092,.004)) for a in np.linspace(0,6.2832,6,endpoint=False)];FF+=[(n0+k*6+j,n0+k*6+(j+1)%6,n0+k*6+6+(j+1)%6,n0+k*6+6+j) for k in range(3) for j in range(6)]
            poly('qfr',np.array(VV),np.array(FF),gd,par=s.b);sk=cloth('#b98f5c',1.2);full_=load==1;rp=plain('#6b4527',.8,40,.4)
            for q in(-1,1):
                fn=(lambda P:smin(.19*((np.abs(P[...,0]/.185)**2.6+np.abs(P[...,1]/.33)**3.2+np.abs(P[...,2]/.27)**3.2)**(1/3.)-1),ell(P,(0,0,.27),(.06,.15,.08)),.07)+.030*noise3(P,.32,4,2)+.012*np.abs(noise3(P*np.array([1,1,.3],'f4'),.12,6,2))) if full_ else (lambda P:ell(P,(0,0,-.02),(.065,.28,.31))+.045*noise3(P,.24,4,2));v,fc=iso(fn,(-.4,-.6,-.6),(.4,.6,.6),80);o=poly('qsack',v,fc,sk,par=s.b);o.location=(q*(.52 if full_ else .43),.06,1.52 if full_ else 1.50)
            for y in(-.13,.25):
                R_=[march(torso,(0,y,1.62),(math.cos(a),0,math.sin(a)),.072) for a in np.linspace(.35,3.14159-.35,30)];X_=.60 if full_ else .47;tube('qrope',[(X_,y,1.52),(X_*.93,y,1.68)]+[tuple(p) for p in R_]+[(-X_*.93,y,1.68),(-X_,y,1.52)],[.013,.013],rp,s.b,0,0,na=8,n=90)
            nf=lambda P:full(P);R_=[np.array(p)-np.array((0,ny,nz)) for p in ringon(nf,(0,-1.265,1.55),(1,0,0),(0,.87,.48),.014)];tube('coll',R_,[.016,.016],rd,s.n,0,0,na=10,n=90);b0=np.array(march(nf,(0,-1.265,1.55),(0,-.87,-.48),.02))-np.array((0,ny,nz));ball(tuple(b0+np.array((0,-.015,-.035))),.042,plain('#d9a441',.35,20,.1),(1,1,1.1),s.n)
    def skin(s,v):
        A=s.A;x,y,z=v.T;nyy=A['ny'];cm=A is CAM;legs=[];fr=A['free'];wn=s01((nyy[0]-y)/(nyy[0]-nyy[1]))*(z>(.95 if cm else .62))
        if cm: wh=s01((z-A['hz'][0])/(A['hz'][1]-A['hz'][0]))*(y<-1.1)
        else: wh=s01((-y-1.02)/.14)*(z>.9)
        for i in range(4):
            q=-1 if i in(0,2) else 1;f=i<2;J=[np.array(p) for p in(A['front'] if f else A['hind'])];side=(x*q>0)&((y<.05) if f else (y>=.05));zt=J[0][1]
            ax=np.interp(z,[p[1] for p in J][::-1],[p[0] for p in J][::-1]);gt=(1-s01((np.abs(y-ax)-.12)/.16))*s01((np.abs(x)-.03)/.08);zr=1-s01((z-(zt-.38))/.42);w=np.where(z<fr,1.,gt*zr)*side;ix=np.flatnonzero(w>.002);zz=z[ix];B=[1-0*zz];hw=(.08,.06) if f else (.13,.08,.06)
            for k,j in enumerate(J[1:]): c=s01((j[1]+hw[k]-zz)/(2*hw[k]));B[-1]=B[-1]*(1-c);B.append(c*(1 if k==0 else 1)) if k==0 else B.append(c)
            # weights of a chain: later bones take over from earlier ones
            T=[s01((j[1]+hw[k]-zz)/(2*hw[k])) for k,j in enumerate(J[1:])];B=[1-T[0]]+[T[k]*(1-T[k+1]) for k in range(len(T)-1)]+[T[-1]];legs.append((ix,w[ix],np.stack(B),J))
        ni=np.flatnonzero(wn>.002);return dict(v=v,legs=legs,ni=ni,wn=wn[ni],wh=wh[ni])
    def pose(s,i,f,k):
        # joint positions of leg i with the foot moved by f along y and lifted while it swings (k)
        front=i<2;J=[np.array(p,float) for p in(s.A['front'] if front else s.A['hind'])];up=s.H
        ft=J[-1]+np.array([f,(.115 if front else .095)*up*k])
        def ik(a,b,l1,l2,sg):
            d=b-a;D=np.linalg.norm(d);m=(l1+l2)*.9995
            if D>m: a=a+d*(1-m/D);d=b-a;D=m
            c=(l1*l1+D*D-l2*l2)/(2*l1*D);h=l1*math.sqrt(max(0,1-c*c));n=d/D;return a,a+n*l1*c+np.array([-n[1],n[0]])*h*sg
        if front:
            l1,l2=np.linalg.norm(J[1]-J[0]),np.linalg.norm(J[2]-J[1]);a,m=ik(J[0].copy(),ft,l1,l2,-1);Q=[a,m,ft]
        else:
            mt=J[2]-J[3];mt=rot2(mt,.30*f/up-.42*k);hk=ft+mt;l1,l2=np.linalg.norm(J[1]-J[0]),np.linalg.norm(J[2]-J[1]);a,m=ik(J[0].copy(),hk,l1,l2,-1);Q=[a,m,a+0*hk if False else hk,ft]
        th=[math.atan2(*(Q[j+1]-Q[j])[::-1])-math.atan2(*(J[j+1]-J[j])[::-1]) for j in range(len(J)-1)];th.append(.75*k);return J,Q,th
    def at(s,t,loc,rz=0,walk=None,yaw=0.,pit=0.,neck=0.,roll=0.):
        from mathutils import Euler
        ph,st,wk=walk or (0.,1.,0.);sw=math.sin(TAU*ph)*wk;c2=math.cos(2*TAU*ph)*wk;cm=s.kind=='camel';idle=(1-wk)*math.sin(t*.5+s.ph)
        s.g.location=loc;s.g.rotation_euler=(0,roll,rz);s.g.scale=(s.sc,)*3
        s.b.location=(.020*sw+.012*idle,0,.012*c2);s.b.rotation_euler=(.010*c2,.022*sw+.008*idle,.015*math.cos(TAU*ph)*wk);s.b.scale=(1,1,1+.006*math.sin(t*1.6+s.ph))
        s.n.rotation_euler=(neck+.055*math.cos(2*TAU*ph+.6)*wk+.025*math.sin(t*.8+s.ph)*(1-wk),0,.50*yaw+.03*sw);s.h.rotation_euler=(pit-neck*.55-.045*math.cos(2*TAU*ph+.2)*wk+.03*math.sin(t*1.1+s.ph),.02*math.sin(t*.7+s.ph),.45*yaw)
        s.tl.rotation_euler=(.06*math.sin(t*.9)+.05,0,.20*math.sin(t*1.7+s.ph)+.16*sw);bl=1-max(0,1-abs(((t+s.ph)%3.9)-.1)/.1)
        for e in s.e: e.scale=(e.scale[0],e.scale[1],1.*max(bl,.08))
        LM=lambda o:np.array(Matrix.LocRotScale(o.location,o.rotation_euler,o.scale));B=LM(s.b);Nn=B@LM(s.n);Hh=Nn@LM(s.h);p=np.array(s.n.location);r=p+np.array(s.h.location);Nn=Nn@np.array(Matrix.Translation(-p));Hh=Hh@np.array(Matrix.Translation(-r));ap=lambda M,v:v@M[:3,:3].T+M[:3,3];PS=[]
        for i in range(4):
            f=k=0.
            if wk:
                q=(ph-((.12,.62,0.,.5) if cm else (.25,.75,0.,.5))[i])%1;A_=min(.42*s.H,.33*st/s.sc)
                if q<.66: f=-A_+2*A_*q/.66
                else: u=(q-.66)/.34;f=A_-2*A_*u*u*(3-2*u);k=math.sin(u*3.1416)**1.2*min(1.,.4+st/1.5)
            PS.append(s.pose(i,f*wk,k*wk))
        for o,K in zip(s.M,s.sk):
            v=K['v'];bv=ap(B,v);out=bv.copy();ix=K['ni'];w=K['wn'][:,None];h=K['wh'][:,None];vv=v[ix];out[ix]=(1-w)*bv[ix]+w*((1-h)*ap(Nn,vv)+h*ap(Hh,vv))
            for (ix,w,W,J),(J_,Q,th) in zip(K['legs'],PS):
                vv=v[ix];a=np.zeros_like(vv);a[:,0]=vv[:,0]+.010*sw
                for j in range(len(J)): c,s_=math.cos(th[j]),math.sin(th[j]);dy,dz=vv[:,1]-J[j][0],vv[:,2]-J[j][1];a[:,1]+=W[j]*(Q[j][0]+dy*c-dz*s_);a[:,2]+=W[j]*(Q[j][1]+dy*s_+dz*c)
                out[ix]=(1-w[:,None])*out[ix]+w[:,None]*a
            o.data.vertices.foreach_set('co',out.astype('f4').ravel());o.data.update();o.data.shade_smooth()
def cow7(fat,col,**k):
    B=Quad('cow',1.,col=col,fat=fat,res=.72);return [B]+[Quad('cow',src=B) for _ in range(6)]
