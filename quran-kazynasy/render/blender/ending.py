# nur.py <shot> still <t> [t..]  |  nur.py <shot> part <k> <n>      env: FPS, W, SPP
import sys,os
A=sys.argv[1:];SH=int(A[0]);sys.argv=sys.argv[:1];exec(open('nur_lib.py').read())
import json
DUR={s['n']:s['dur'] for s in json.load(open('nur_shots.json'))}[SH];DUR=9.5;S5=math.sin
WARM=(1,.64,.38);RIM=(1,.66,.40)
def day(elev=7,k=.30,sunp=(-4,-3.2,2.9),e=2.7,fill=26,rim=95): 
    r=world(elev,230,k);r+=(Lt('SUN',sunp,(0,0,1),e,WARM,.06),Lt('AREA',(2.2,-3,2.4),(0,0,1.1),fill,(1,.74,.55),2.2))
    if rim: Lt('AREA',(-1.8,2.6,2.8),(0,0,1.3),rim,RIM,1.4)
    return r
def street(alt=False,lan=True):
    src=STREET
    if alt:
        for a,b in(('#b5402c','#6b4a8c'),('#2f7f86','#c98a2e'),('#d79a34','#3f7d4a')): src=src.replace(a,b)
        random.seed(23)
        for i,cc in enumerate(('#d9cdb8','#b9a68e','#cfb7a0','#a98f7a')): walls[i]=plain(cc,.92,3.,.5,.2,.05)
    exec(src,globals())
    if lan: exec(LANT,globals())
    street_vines()
def cavein(entr=1.25):
    rock=smat('#a88160',.93,1.6,.7,.09,.28)
    def fn(P):
        c=smin(ell(P,(0,-.2,.5),(3.7,4.1,3.1)),cap(P,(.35,3,.75),(.35,9,.75),entr,entr*1.15),.7);n=noise3(P*[1,1,.8],1.7,3,4);return -(c+.34*n+.10*np.abs(noise3(P,.6,8,2)))
    v,f=iso(fn,(-5,-5.2,-.4),(5,6.2,4.4),150);poly('cave',v,f,rock)
    g=smat('#c79c6b',.95,5,.5,.04,.2);field(lambda x,y:.05*noise2(x,y,1.3,4)-.01+.02*np.clip(y-5,0,99),-26,26,-6,46,220,220,g);hills(smat('#a9825f',.95,.6,.6,.3),4,40,110)
    rocks(46,(-3.3,3.3,-2.6,4.6),rock,(.04,.20),avoid=lambda x,y,s:abs(x)<1.75 and -2.3<y<2.1 or SH==11 and abs(x+.1)<1.7 and y>1.2,seed=6);lf=smat('#5b8038',.7,9,.2,.01,.3);tr=smat('#6b4a30',.9,12,.5,.02)
    T=tree(lf,tr,3)
    T.location=(-1.7,11.5,0);clone(T,(2.9,13,0),2,1.15);clone(T,(-4.2,17,0),1,1.3);clone(T,(5.2,20,0),3,1.4)
    grass(160,(-6,7,6.6,18),smat('#7f9a4a',.8,9,.1,.01));vines([(x,4.15+.1*math.sin(x*9),2.25-.55*abs(x-.35)**2) for x in(-.78,-.55,-.30,.0,.72,1.0,1.22,1.46)],(.3,.75) if SH!=11 else (.10,.26),6,(.08,.13));return rock,g,lf
def infill(e=20,col=(1,.72,.5)): Lt('AREA',(-1.1,-2.9,1.75),(0,.6,.7),e,col,1.0);Lt('AREA',(0,-.2,2.75),(0,.3,0),e*.55,(1,.84,.68),1.6);return Lt('AREA',(1.3,-2.7,1.7),(0,.6,.6),e*.5,(.75,.82,1),1.0)
def mound(snow=False,flat=False):
    rk=smat('#a37d5c',.93,1.1,.7,.14,.28,snow);gr=smat('#c9a873',.95,3,.5,.05,.2,snow)
    def fn(P):
        d=smin(smin(ell(P,(0,1.2,0),(4.6,3.4,3.5)),ell(P,(-3.4,1.8,0),(3.2,2.6,2.3)),.8),ell(P,(3.3,2.0,0),(3.4,2.8,2.7)),.8)+.42*noise3(P*[1,1,.75],2.1,3,4)+.10*np.abs(noise3(P,.7,9,2));return smax(d,-(cap(P,(.1,-4.5,.55),(.1,1.6,.6),1.02,.9)+.12*noise3(P,.8,5,2)),.16)
    v,f=iso(fn,(-7.6,-3.4,-.4),(7.6,5.4,4.6),190);mo=poly('mound',v,f,rk)
    if not snow: drape(mo,[-1.25,-1.02,-.80,-.52,-.2,.12,.42,.70,.98,1.22,1.42],lambda x:1.62+.32*math.cos((x-.1)*1.25),(.28,.62),4)
    return rk,gr
if SH in(1,27):
    # aerial: flat valley, city, ring of mountains
    rnd=random.Random(9);far=SH==27
    pk=[(rnd.uniform(-130,130),rnd.uniform(60,165),rnd.uniform(16,38),rnd.uniform(13,24)) for _ in range(26)]+[(sx*rnd.uniform(48,85),rnd.uniform(-20,60),rnd.uniform(12,26),rnd.uniform(11,18)) for sx in(-1,1) for _ in range(7)]
    def H(X,Y):
        h=np.zeros_like(X)
        for a,b,c,w in pk: h=np.maximum(h,c*np.exp(-(np.hypot(X-a,Y-b)/w)**1.3))
        return h*(1+.30*noise2(X,Y,11,5))+.25*noise2(X,Y,9,2)
    field(H,-150,150,-70,180,420,360,smat('#c39468',.95,.12,.7,.9,.28))
    if not far:
        W_=[smat(c,.92,.5,.3,.05,.12) for c in('#e0c398','#d0ab7c','#ead5b2','#c39a6c')];rd=smat('#a5563a',.8,.6,.3,.05);dk=smat('#2a1c12',.9);B=[]
        for i in range(7):
            w,d,h=rnd.uniform(2.2,3.4),rnd.uniform(2.2,3.4),rnd.uniform(1.8,3.6);g=empty((0,0,-90))
            for l,sz,m in(((0,0,h/2),(w,d,h),W_[i%4]),((0,0,h+.08),(w+.16,d+.16,.22),W_[(i+1)%4])):
                o=boxm(l,sz,m,.06);o.parent=g
            for s_ in(-1,1): o=boxm((s_*w*.25,-d/2,h*.62),(.34,.10,.5),dk,.01);o.parent=g
            o=boxm((0,-d/2,.55),(.6,.10,1.1),smat('#5a3a22',.8),.02);o.parent=g
            if i%3==1: ball((0,0,h+.1),min(w,d)*.36,W_[2],(1,1,.95),g,4)
            if i%3==2: o=boxm((w*.15,d*.1,h+.7),(w*.55,d*.55,1.2),W_[(i+2)%4],.05);o.parent=g
            B.append(g)
        for i in range(-8,9):
            for j in range(0,17):
                x=i*4.1+rnd.uniform(-.5,.5);y=j*4.1+rnd.uniform(-.5,.5)
                if abs(i)<1 or math.hypot(x/34,(y-30)/34)>1: continue
                clone(B[rnd.randrange(7)],(x,y,0),rnd.choice((0,1.5708,3.1416,-1.5708))+rnd.uniform(-.08,.08),rnd.uniform(.9,1.25))
        for x,y in((-3.4,52),(3.4,52),(-3.4,2),(3.4,2)): cyl((x,y,0),(x,y,9),1.2,W_[1]);cyl((x,y,9),(x,y,11.4),1.6,rd,.02)
        T=tree(smat('#5f8038',.7,4,.2,.02,.3),smat('#6b4a30'),4,1500)
        for k in range(38): a=rnd.uniform(0,6.28);clone(T,(math.cos(a)*rnd.uniform(35,44),30+math.sin(a)*rnd.uniform(35,42),0),a,rnd.uniform(.9,1.6))
        world(9,20,.34);Lt('SUN',(30,40,17),(0,20,0),4.2,(1,.66,.38),.03);Lt('SUN',(-10,-30,20),(0,0,0),.5,(1,.8,.7),.4)
        def frame(t): e=t/DUR;camera((-9+7*e,-34+13*e,15.5-2.5*e),(0+1*e,30,3.2),32,16)
    else:
        rk,_=mound();mo=bpy.data.objects['mound'];mo.location=(7,6,-.2);mo.scale=(1.5,)*3
        T=tree(smat('#55743a',.7,4,.2,.02,.3),smat('#5b402a'),4,3000);
        for x,y,s_ in((-4,4,1.7),(-7.5,8,2.1),(-9,2,1.5),(16,1,1.6),(-3,13,1.9)): clone(T,(x,y,.1),x,s_)
        T.location=(0,0,-90);rocks(70,(-22,26,-14,14),rk,(.1,.6),avoid=lambda x,y,s:y<-8 and abs(x-3)<4)
        bg,sk=world(4,5,.42);Lt('SUN',(9,60,9),(3,0,2),4.6,(1,.50,.22),.03);Lt('SUN',(-14,-30,20),(0,0,0),.8,(1,.72,.62),.5)
        sb=ball((-22,170,14),6.5,glow((1,.62,.26),9),(1,1,1),None,4)
        def frame(t): e=sm(0,DUR,t)*.6+.4*t/DUR;camera((3-1.5*e,-13-13*e,2.6+4.6*e),(2,14,4.6),34,16);sb.location=(-22,170,15-4*t/DUR)
elif SH==2:
    # a blank-paged manuscript opens on a wooden stand
    tb=plain('#6b4327',.45,5,.5,.35,.01);boxm((0,0,-.06),(3.4,1.9,.12),tb,.03);boxm((0,3.,1.2),(9,.2,5),plain('#b48a62',.95,1.4,.6,.25,.06),.02);lea=plain('#7c2f22',.5,40,.35,.2,.004);pg=smat('#f3e6c8',.85,9,.12,.003,.05)
    for q in(-1,1):
        o=boxm((q*.36,.0,.10),(.80,1.02,.05),tb,.02);o.rotation_euler=(0,-q*.20,0)
    def sheet(q,open_=1.,lift=0,n=40):
        u=np.linspace(0,1,n);a=.20+lift;x=u*.66*math.cos(a);z=.155+u*.66*math.sin(a)+.055*np.sin(np.minimum(1,u*2.2)*3.1416)*(1-.4*u);return q*x,z
    def pages(q,k):
        x,z=sheet(q);z=z-k*.006;Y=np.linspace(-.46,.46,2);V=np.concatenate([np.column_stack([x,np.full(40,y),z]) for y in Y]);F=np.array([(i,i+1,i+41,i+40) for i in range(39)]);return poly('pg',V,F,pg)
    for q in(-1,1):
        for k in range(7): pages(q,k)
        o=boxm((q*.345,0,.158),(.72,1.0,.018),lea,.006);o.rotation_euler=(0,-q*.20,0)
    fly=[poly('fly',np.zeros((80,3)),np.array([(i,i+1,i+41,i+40) for i in range(39)]),pg) for _ in range(3)]
    def turn(ob,p):
        a=.20+(3.1416-.40)*p;u=np.linspace(0,1,40);b=1.1*S5(p*3.1416);an=a+b*(u-.35)*(-1 if p<.5 else -1);dx=np.cumsum(np.cos(an))*.66/40;dz=np.cumsum(np.sin(an))*.66/40;V=np.concatenate([np.column_stack([dx,np.full(40,y),.17+np.maximum(dz,.01)]) for y in(-.46,.46)]);ob.data.vertices.foreach_set('co',V.astype('f4').ravel());ob.data.update();ob.data.shade_smooth()
    def oil(x,y):
        o=lathe('lamp',[(0,.10,1),(.03,.12,1),(.07,.13,1),(.11,.09,1),(.12,.05,1)],plain('#9a5b30',.5,20,.3),nz=30,na=60,thick=.01);o.location=(x,y,0);return fire((x,y-.02,.08),.10)
    f1,f2=oil(-1.02,.22),oil(1.08,.34)
    for f in(f1,f2):
        f.root.scale=(.34,)*3
        for c in f.root.children:
            if c.name.startswith('Cone'): c.hide_render=True
    dust=[ball((0,0,0),.004,glow((1,.8,.5),3),(1,1,1),None,1) for _ in range(40)];rr=np.random.default_rng(2).uniform(0,1,(40,4))
    world(5,230,.05);Lt('AREA',(-1.6,-1.2,2.4),(0,0,.1),42,(1,.72,.45),.9);Lt('AREA',(1.8,1.5,1.8),(0,0,.1),22,(1,.6,.35),.8)
    def frame(t):
        for i,ob in enumerate(fly): turn(ob,min(.999,max(.001,sm(.5+i*1.5,3.0+i*1.7,t))))
        for f in(f1,f2): f(t)
        for o,(a,b,c,d) in zip(dust,rr): o.location=(-1.2+2.4*a+.06*S5(t*.6+d*6),-.7+1.4*b,.2+((c+t*.02*(1+d))%1)*1.0)
        e=sm(0,DUR,t);camera((.10-.1*e,-2.45+.62*e,1.62-.12*e),(0,-.02,.18),50,3.5,(0,-.1,.2))
elif SH in(3,21):
    street(SH==21);random.seed(3);day()
    if SH==3:
        ppl=[(TOWN[i],p) for i,p in enumerate(((-.75,1.2,1.2),(.18,3.6,0),(.95,2.2,-1.3),(.45,5.2,3.14),(-.7,6.4,.4),(.9,8.4,2.6)))];ac=[(Act(o,p[:2]+(0,),p[2]),p) for o,p in ppl]
        W={1:Path(lambda t:(.18+.10*S5(t*.45),3.6-.42*t)),3:Path(lambda t:(.45+.08*S5(t*.4),5.2+.38*t)),4:Path(lambda t:(-.7+.02*t+.06*S5(t*.5),6.4-.33*t))}
        def frame(t):
            for i,(a,(x,y,rz)) in enumerate(ac):
                if i in W: p,h,w=W[i](t);a.at(t,p+(0,),h,walk=w,yaw=(.25*S5(t*.7) if i==1 else 0))
                else: k=sm(1+i,2+i,t)*(1-sm(5+i,6.2+i,t));a.at(t,yaw=.35*S5(t*.6+i),pit=.10*S5(t*.9+i),R=blend('rest','offer',k,-1),L=blend('rest','fwd',k*(i%2),1))
            e=t/DUR;camera((-.75+1.3*e,-3.9+.3*e,1.35),(.05+.15*e,2.5,1.05),35,4,(0,2,1))
    else:
        B=Act(CAST['B'],(0,-1.2,0),3.14);ac=[(Act(dict(TOWN[(i+3)%6],cloak=c,hatc=h),p[:2]+(0,),p[2]),p) for i,(p,c,h) in enumerate((((-.85,3.0,.7),'#c9b45a','#7a3f6b'),((.85,3.6,-.6),'#7fa08a','#efe6d2'),((.35,6.4,0),'#b5677a','#efe6d2'),((-.55,8.0,3.14),'#5a7fa8','#d8a24a')))]
        slow=lambda t,a,b:t if t<a else a+(b-a)*(lambda q:q-q*q/2)(min(1,(t-a)/(b-a)))
        WB=Path(lambda t:(.05*S5(t*.6),-1.2+.44*slow(t,3.9,5.5)));W={2:Path(lambda t:(.35+.05*S5(t*.5),6.4-.36*t)),3:Path(lambda t:(-.55,8.0+.34*t))}
        def frame(t):
            lk=sm(4.6,5.6,t);p,h,w=WB(t);y=p[1]
            B.at(t,p+(0,),h,walk=w,yaw=.50*S5((t-1)*1.2)*(1-lk)+lk*.60*S5((t-4.9)*1.35),pit=-.10*lk,L='bag')
            for i,(a,(x,yy,rz)) in enumerate(ac):
                if i in W: p,h,w=W[i](t);a.at(t,p+(0,),h,walk=w,yaw=-.2*(i==2))
                else: a.at(t,yaw=(.35*S5(t*.7+i))*(1-sm(5,6,t))+(-.25 if i else .25)*sm(5,6,t),R=blend('rest','offer',sm(1,2,t)*(1-sm(4,5,t)),-1))
            camera((.55,y-3.1+.35*t/DUR,1.75),(.05,y+1.6,1.05),38,3,(0,y,1.1))
elif SH in(4,5):
    street();day();P_=((-.74,.05,.42),(.02,.10,0),(.76,.03,-.42));ac=[Act(CAST[k],p[:2]+(0,),p[2]) for k,p in zip('ABC',P_)];bk=[Act(TOWN[0],(-.75,5.8,0),.2),Act(TOWN[1],(.85,7.6,0),-2.8)]
    chat=lambda t,a,b,p=0: 0. if t<a or t>b else max(0,.42*abs(S5(t*7.1+p))+.38*abs(S5(t*11.3+p*2))+.25*S5(t*4.3+p)-.12)*min(1,(t-a)*8,(b-t)*8)
    def frame(t):
        if SH==4:
            # A talks to the others, B asks something, all three laugh, then hands go to the heart and they look up
            g1=ges(t,.35,2.2);g2=ges(t,2.45,3.7);lf=sm(3.7,3.95,t)*(1-sm(5.0,5.35,t));hb=lf*abs(S5(t*11));u=sm(5.6,6.6,t);h=spring((t-5.45)/.75)
            A_,B_,C_=ac
            A_.at(t,yaw=(.42+.10*S5(t*2.3))*(1-u)-.30*u,pit=(-.05+.07*S5(t*6.2)*g1-.13*lf)*(1-u)-.24*u,roll=.13*S5(t*2.1)*(1-u)+.06*lf,op=max(chat(t,.4,2.3),.75*hb),smile=.6+.5*lf,mw=.5+.4*lf,happy=lf,lean=.07*g1-.07*lf-.05*u,side=.05*S5(t*2.6)*g1,sq=.018*hb,
                R=pose('clasp',-1)*(1-g1)+pose('open',-1)*g1+np.array([0,0,.02,.03,0,.05]+[0]*6)*g1*S5(t*6.5),L=(pose('clasp',1)*(1-g1)+(pose('raise',1)*.55+pose('open',1)*.45)*g1)*(1-h)+pose('chest',1)*h+np.array([0,0,.02,.02,0,.05]+[0]*6)*g1*S5(t*6.5+1.2))
            tl=sm(1.9,2.5,t);B_.at(t,yaw=(-.50*(1-tl)+.46*tl*(1-lf)-.10*lf)*(1-u),pit=(-.06+.05*S5(t*7)*g2-.13*lf)*(1-u)-.27*u,roll=(-.10+.20*g2)*(1-u),op=max(chat(t,2.45,3.7,2.),.8*hb),smile=.6+.5*lf,mw=.45+.4*lf,happy=lf,lean=.05*g2-.09*lf-.05*u,side=.06*g2+.03*S5(t*11)*lf,sq=.025*hb,
                R=(pose('clasp',-1)*(1-g2)+pose('raise',-1)*g2)*(1-h)+pose('chest',-1)*h+np.array([0,0,0,.05,0,0]+[0]*6)*g2*S5(t*9),L='clasp')
            nd=sm(1.0,1.2,t)*(1-sm(2.0,2.2,t));C_.at(t,yaw=(-.42+.06*S5(t*1.7))*(1-u)+.26*u,pit=(.09*S5(t*9)*nd-.12*lf)*(1-u)-.23*u,roll=(.08*S5(t*1.6)-.06*lf)*(1-u),op=.7*lf*abs(S5(t*11+.8)),smile=.6+.5*lf,mw=.45+.45*lf,happy=lf,lean=.04*nd-.08*lf-.05*u,sq=.018*hb,R=pose('clasp',-1)*(1-h)+pose('chest',-1)*h,L='clasp' if h<.02 else pose('clasp',1)*(1-h)+pose('rest',1)*h)
            e=sm(0,DUR,t);camera((-.12+.18*e,-4.5+.62*e,1.14),(.0,0,.99),47,2.2,(0,-.1,1.1))
        else:
            k=sm(1.0,2.4,t);b=sm(4.3,4.6,t)*(1-sm(5.6,6,t))
            for i,a in enumerate(ac): a.at(t+8.5,yaw=(-.16,0,.14)[i]+(.30,.0,-.30)[i]*b,pit=-.10-.17*k*(1-b),roll=(.05,-.04,-.05)[i]+.05*S5(t*1.1+i),smile=.6+.35*k,mw=.35+.35*k,lean=-.03-.03*k,big=1+.06*k*(1-b),happy=.0 if i!=1 else b*.0,R='chest' if i else 'clasp',L='chest' if not i else ('clasp'))
            for a in ac: next(n for n in a.D['ge'].node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs['Emission Strength'].default_value=3.6+2.4*k
            e=sm(0,DUR,t);camera((.16-.16*e,-3.45+.55*e,.98),(.02,0,1.13+.03*e),47,2.4,(0,-.2,1.2))
        bk[0].at(t,(-.75,5.8-.30*(t+(8.5 if SH==5 else 0)),0),0,walk=4.6);bk[1].at(t,(.85,7.6+.25*t,0),3.14,walk=4.4)
elif SH in(6,7):
    street();day()
    if SH==6:
        P_=((-.62,.1,.16),(.10,-.18,0),(.74,.12,-.16));ac=[Act(CAST[k],p[:2]+(0,),p[2]) for k,p in zip('ABC',(P_[0],P_[1],P_[2]))]
        tw=[Act(TOWN[i],p[:2]+(0,),p[2]) for i,p in enumerate(((-1.35,2.6,.5),(1.3,2.9,-.5),(-.45,4.0,.1),(.55,4.6,0)))]
        def frame(t):
            u=sm(.6,1.5,t);q=ges(t,2.35,5.7);h=ges(t,6.3,11)
            for i,a in enumerate(ac):
                op=voice(6,t,'ABC'[i]);qi=ges(t,2.35+.15*i,5.7)
                a.at(t,yaw=(.16,0,-.16)[i]*(1-u)+.06*S5(t*1.3+i)*q,pit=-.10*u-.09*q-.05*h+.05*S5(t*5+i*.6)*op,roll=.05*S5(t*1.2+i*2),op=op,smile=.45+.3*h,mw=.6,lean=-.04*q,side=.03*S5(t*2+i)*q,big=1+.05*q,
                    R=pose('clasp',-1)*(1-max(qi,h))+(pose('open',-1) if i==2 else pose('raise',-1) if i==1 else pose('chest',-1))*qi*(1-h)+pose('chest',-1)*h+WG*q*S5(t*5),L=pose('clasp',1)*(1-qi)+(pose('open',1) if i==0 else pose('clasp',1))*qi+WG*q*S5(t*5+1)*(i==0))
            for i,a in enumerate(tw): a.at(t,yaw=(.2,-.2,0,0)[i]+.12*S5(t*.8+i))
            e=t/DUR;camera((-.45+.75*e,-3.5+.25*e,.55),(.05,0,1.04),42,2.8,(0,-.1,1))
    else:
        ps=((-.95,.25,.55),(-.40,.75,.25),(.22,.35,-.25),(.86,.7,-.55),(1.35,1.9,-.4));ac=[Act(TOWN[i],p[:2]+(0,),p[2]) for i,p in enumerate(ps)]
        def frame(t):
            for i,a in enumerate(ac):
                side=(1,1,-1,-1,-1)[i];w=.5+.5*S5(t*1.1+i*1.3);g=ges(t,.8+i*.9,2.6+i*.9)+ges(t,5.4+i*.6,7+i*.6);tk=(i in(0,2))*g+(i in(1,3))*ges(t,3.2+i*.5,5.2+i*.5)
                a.at(t,yaw=side*(.52*w-.10),pit=.05+.06*S5(t*6+i)*min(1,tk),roll=.12*side*w,op=min(1,tk)*max(0,.5*abs(S5(t*7.3+i))+.3*S5(t*11+i)-.12),smile=-.55,mw=.42,lean=.05+.07*min(1,tk),side=-.05*side*w,bl=(.60+.05*S5(t+i))*(1-max(0,1-abs(((t+i*1.1)%3.7)-.11)/.11)),R=pose('clasp',-1)*(1-min(1,g))+pose(('raise','open','raise','open','clasp')[i],-1)*min(1,g)+WG*min(1,g)*S5(t*6.5+i),L=pose('clasp',1)*(1-min(1,g))+pose(('clasp','clasp','open','chest','clasp')[i],1)*min(1,g))
            e=t/DUR;camera((.1,-3.6+.8*e,1.35-.05*e),(.18,.4,1.08),42,2.8,(0,.4,1.1))
elif SH==8:
    wl=plain('#b98e63',.95,1.6,.6,.22,.05);fl=plain('#8f6a48',.9,3,.5,.25,.03);boxm((0,0,-.05),(7,6,.1),fl,.01);boxm((0,2.6,1.6),(7,.3,3.4),wl,.03)
    for q in(-1,1): boxm((q*2.8,0,1.6),(.3,6,3.4),wl,.03)
    for k in range(6): boxm((-2.6+k*1.05,0,3.05),(.16,6,.18),wood,.03)
    boxm((0,0,3.2),(7,6,.1),wood,.01);nm,nt1,nb=nt('sky');nb.inputs['Base Color'].default_value=(.02,.05,.16,1);nb.inputs['Emission Color'].default_value=(.10,.20,.55,1);nb.inputs['Emission Strength'].default_value=.8
    boxm((1.15,2.44,1.95),(.86,.04,.86),nm,.01)
    for a,b in(((1.15,2.42,2.42),(1.1,.14,.10)),((1.15,2.40,1.48),(1.16,.2,.10)),((.68,2.42,1.95),(.10,.14,.9)),((1.62,2.42,1.95),(.10,.14,.9)),((1.15,2.43,1.95),(.05,.06,.9))): boxm(a,b,wood,.02)
    boxm((-1.25,2.3,1.75),(1.5,.36,.07),wood,.02)
    def pt(x,y,z,s_,c): o=lathe('pot',[(0,.12,1),(.08,.2,1),(.3,.27,1),(.5,.17,1),(.56,.12,1),(.62,.15,1),(.64,.13,1)],plain(c,.7,14,.35),na=64,nz=60,yr=1,thick=.015);o.location=(x,y,z);o.scale=(s_,)*3
    for a in((-1.7,2.3,1.79,.5,'#a8552f'),(-1.25,2.3,1.79,.62,'#7d6a4a'),(-.8,2.3,1.79,.45,'#8d4527'),(-2.2,1.9,0,1.3,'#8d4527'),(2.2,1.8,0,1.5,'#a8552f'),(1.75,2.1,0,.9,'#7d4128')): pt(*a)
    rug=cloth('#8c3427',.5);rb=cloth('#d6b06a',.5);boxm((0,.05,.012),(3.3,2.3,.024),rb,.01);boxm((0,.05,.02),(3.1,2.1,.03),rug,.01);boxm((0,.05,.026),(2.5,1.5,.03),cloth('#274a5c',.5),.01)
    br=plain('#c98a45',.75,9,.5,.35,.02)
    for x,y,s_ in((-.34,-.42,1),(-.14,-.56,.85),(.42,-.50,.95)): ball((x,y,.08),.12*s_,br,(1.25,1,.55),None,4)
    bagm=cloth('#9a7045',.7);v,f=iso(lambda P:smin(ell(P,(0,0,0),(.8,.6,.75)),cap(P,(0,0,.6),(0,0,1.0),.25,.42),.2),(-1.2,-1,-1.2),(1.2,1,1.6),60)
    for x,y,s_,r in((.72,-.62,.20,.3),(-.86,-.52,.17,1.)): o=poly('bag',v,f,bagm);o.location=(x,y,s_*.75);o.scale=(s_,)*3;o.rotation_euler=(0,0,r)
    lp=lathe('lamp',[(0,.10,1),(.03,.12,1),(.07,.13,1),(.11,.09,1),(.12,.05,1)],plain('#9a5b30',.5,20,.3),nz=30,na=60,thick=.01);lp.location=(.12,-.18,.04);f1=fire((.12,-.20,.13),.42);f1.root.scale=(.36,)*3
    for c_ in f1.root.children:
        if c_.name.startswith('Cone'): c_.hide_render=True
    ac=[Act(CAST['A'],(-.98,.35,0),.75,True),Act(CAST['B'],(.05,.72,0),0,True),Act(CAST['C'],(1.05,.35,0),-.75,True)];world(4,230,.02);night(.25,False);Lt('AREA',(-1.4,-3.0,2.4),(0,0,.7),62,(1,.78,.58),1.8);Lt('AREA',(1.15,2.2,2.0),(0,0,.6),9,(.45,.6,1),.8)
    def frame(t):
        f1(t);k1=ges(t,2.55,4.3);k2=ges(t,4.55,7.0);n=sm(7.6,8.1,t);nod=.10*S5(t*6.5)*n*(1-sm(9.8,10.4,t));hp=sm(8.4,8.7,t)*(1-sm(9.6,10,t))
        ac[0].at(t,yaw=.10+.22*S5(t*1.2)*k1+.14*k2,pit=.07*S5(t*6.5)*k1+nod,roll=.10*k1-.05*k2,op=voice(8,t,'A'),smile=.4+.4*n,lean=.10*k1,side=.04*k1,R=pose('lap',-1),L=pose('lap',1)*(1-k1)+pose('open',1)*k1+WG*k1*S5(t*7))
        ac[1].at(t,yaw=-.48*sm(2.2,2.7,t)*(1-sm(4.6,5.1,t))+.48*sm(4.6,5.1,t)*(1-sm(7,7.6,t)),pit=.02+nod,roll=-.09*k1+.09*k2,smile=.5+.5*n,mw=.45+.3*n,happy=hp,lean=.04*n,R='lap',L='lap')
        ac[2].at(t,yaw=-.14-.12*k1+.18*S5(t*1.3)*k2,pit=.07*S5(t*6)*k2+nod-.10*sm(4.8,5.4,t)*(1-sm(6.4,7,t)),roll=-.10*k2,op=voice(8,t,'C'),smile=.5+.4*n,lean=.08*k2,side=-.04*k2,R=pose('lap',-1)*(1-k2)+pose('open',-1)*k2+WG*k2*S5(t*6.6),L=pose('lap',1)*(1-k2)+pose('chest',1)*k2)
        e=t/DUR;camera((-.35+.7*e,-3.55+.3*e,1.42),(.04,.2,.66),40,3,(0,.2,.8))
elif SH==9:
    wm=smat('#cda57a',.93,1.3,.6,.08,.22)
    def fn(P):
        w=np.maximum(np.maximum(np.abs(P[...,1])-.6,np.abs(P[...,0])-9),P[...,2]-3.9);ar=smin(np.maximum(np.abs(P[...,0])-1.15,P[...,2]-1.9),np.hypot(P[...,0],P[...,2]-1.9)-1.15,.02);ba=np.maximum(np.maximum(np.abs(P[...,1])-.6,P[...,2]-4.35),np.abs((P[...,0]+20.45)%.9-.45)-.24);w=smin(w,ba,.03)
        for q in(-1,1): w=smin(w,np.maximum(np.hypot(P[...,0]-q*2.35,P[...,1]+.25)-.98,P[...,2]-5.0),.06)
        return smax(w,-ar,.06)+.025*noise3(P,.8,3,3)
    v,f=iso(fn,(-9.3,-1.5,-.2),(9.3,.9,5.2),230);poly('gate',v,f,wm)
    for q in(-1,1): cyl((q*2.35,-.25,5.0),(q*2.35,-.25,6.6),1.2,plain('#9a4a2c',.8),.02);boxm((q*1.55,-.1,1.2),(.9,.10,2.4),wood,.02)
    random.seed(4)
    for k in range(22):
        x=random.uniform(-9,9);y=random.uniform(2.6,18);h=random.uniform(2.4,5.2)
        if abs(x)<2.2: continue
        w=random.uniform(2,3);boxm((x,y,h/2),(w,w,h),walls[k%4],.06);boxm((x,y,h+.06),(w+.16,w+.16,.2),walls[(k+1)%4],.04);boxm((x-(1 if x>0 else -1)*w/2,y,h*.65),(.1,.5,.6),dark,.02)
    H=lambda x,y:.06*noise2(np.asarray(x,float),np.asarray(y,float),1.7,4)*np.clip(np.abs(np.asarray(x,float))-.8,0,1.2)
    field(H,-24,24,-14,26,260,220,smat(SAND,.95,5,.6,.04));hills(smat('#a9825f',.95,.6,.6,.3),4,40,110);rocks(46,(-6,6,-8,-.9),wm,(.05,.34),avoid=lambda x,y,s:abs(x)<1.5)
    T=tree(smat('#55743a',.7,9,.2,.01,.3),smat('#5b402a'),4);T.location=(-4.4,-2.6,0);clone(T,(4.9,-2.2,0),2,1.1);grass(130,(-6,6,-7,-1),smat('#8f9450',.8,9,.1,.01),avoid=lambda x,y,s:abs(x)<1.3)
    bg,sk=world(3,60,.36);Lt('SUN',(5,7,3.4),(0,-2,.6),3.6,(1,.50,.24),.04);Lt('AREA',(-2.6,-8,2.6),(0,-3,1),110,(1,.68,.5),3);Lt('AREA',(3,-7,3),(0,-3,1),50,(.65,.72,1),3)
    ex=glow((1,.55,.2),14)
    for q in(-1,1): ball((q*1.32,-.98,2.35),.09,ex,(1,1,1.3));d=Lt('POINT',(q*1.2,-1.25,2.3),(0,0,0),28,(1,.55,.25),.1)
    ac=[Act(CAST['A'],(-.62,0,0),0),Act(CAST['B'],(.10,0,0),0),Act(CAST['C'],(.74,0,0),0)];dg=Dog();W=[Path(lambda t,i=i:((-.62,.10,.76)[i]+.04*S5(t*.6+i*2),-.2-.44*t+(.0,.55,.15)[i]+.05*S5(t*.5+i))) for i in range(3)]+[Path(lambda t:(-1.22+.06*S5(t*.7),-.75-.44*t),stride=.40)]
    def frame(t):
        y=-.2-.44*t
        for i,a in enumerate(ac): lb=(sm(2.6,3.5,t)*(1-sm(4.6,5.5,t)) if i==1 else 0);p,h,w=W[i](t);a.at(t,p+(0,),h,walk=w,yaw=(.22,0,-.22)[i]*S5(t*.8+i)+.85*lb)
        p,h,w=W[3](t);dg.at(t,p+(0,),h,.25*S5(t*.8),0,walk=w,sc=1.12);camera((.75-.5*t/DUR,y-4.3,.98),(-.12,y+.4,1.10),38,3,(0,y,1.))
elif SH==10:
    px=lambda y:1.1*np.sin(np.asarray(y,float)*.23)
    def H(x,y): x=np.asarray(x,float);y=np.asarray(y,float);d=np.abs(x-px(y));m=np.clip((d-.9)/2.6,0,1);return .34*np.clip(y,-20,40)+m**1.5*(1.1+1.5*noise2(x,y,3.4,3))*(1+np.clip(d-3,0,20)*.16)+.03*noise2(x,y,.8,5)
    rk=smat('#a88160',.93,1.1,.7,.1,.28);field(H,-22,22,-9,40,320,330,rk);rocks(120,(-7,7,-6,22),rk,(.08,.55),H,lambda x,y,s:abs(x-px(y))<.75+s,3);grass(170,(-5,5,-5,14),smat('#93934f',.8,9,.1,.01),H,lambda x,y,s:abs(x-px(y))<.8)
    T=tree(smat('#5b7a3a',.7,9,.2,.01,.3),smat('#5b402a'),4);T.location=(-4.2,5,float(H(-4.2,5))-.1);clone(T,(-5,14,float(H(-5,14))-.4),1,1.3)
    hm=hills(smat('#a9825f',.95,.3,.6,.4),7,60,150,120,62,18);world(8,205,.36);Lt('SUN',(-9,-4,6.5),(0,3,1),3.6,(1,.68,.42),.04);Lt('AREA',(4,-7,6),(0,2,2),160,(1,.76,.6),4)
    ac=[Act(CAST['A']),Act(CAST['B']),Act(CAST['C'])];dg=Dog();W=[Path(lambda t,i=i:(lambda y:(float(px(y)),y))(2.4-.95*i+.36*t+(.0 if i else .15))) for i in range(3)]+[Path(lambda t:(lambda y:(float(px(y))+.35,y))(3.6+.36*t),stride=.40)]
    def frame(t):
        for i,a in enumerate(ac): (x,y),h,w=W[i](t);a.at(t,(x,y,float(H(x,y))-.03),h,walk=w,yaw=.25*S5(t*.6+i*2),pit=-.12,lean=.06)
        (x,y),h,w=W[3](t);dg.at(t,(x,y,float(H(x,y))),h,.3*S5(t*.7),-.1,walk=w,sc=1.1);y=1.4+.36*t;b=float(H(px(y),y));camera((float(px(y))+1.7,y-5.0,b+1.5),(float(px(y))-.1,y+1.6,b+1.35),32,5,(0,y,b+1))
elif SH in(11,12,13,14,15,16,18,19,20):
    def beds(ac): return [Blanket(c,b,a.s) for a,(c,b) in zip(ac,(('#8d7a55','#e6d6b0'),('#59708f','#e2d2ac'),('#a05a3c','#e8cf9c')))],[pillow(c) for c in('#d8c8a4','#c9b48c','#cdbb98')]
    rock,gr,lf=cavein();world(9 if SH not in(13,) else 4,150,.40)
    if SH==11:
        Lt('SUN',(3,12,6.5),(0,3,0),4.2,(1,.74,.48),.04);infill(26);Lt('AREA',(.2,1.2,2.3),(0,4.4,.9),46,(1,.76,.55),1.2);ac=[Act(CAST['A']),Act(CAST['B']),Act(CAST['C'])];dg=Dog()
        ez=lambda t,a,b:t if t<a else a+(b-a)*(lambda q:q-q*q/2)(min(1,(t-a)/(b-a)))
        def line(y0,y1,pts):
            ys,xs=zip(*pts);return lambda y:float(np.interp(-y,[-q for q in ys],xs))
        def mk(y0,v,ts,te,pts):
            f=line(0,0,pts);g_=lambda y:sum(f(y+d) for d in(-.6,-.45,-.3,-.15,0,.15,.3,.45,.6))/9;return lambda t:(lambda y:(g_(y),y))(y0-v*ez(t,ts,te))
        W=[Path(mk(7.4,.52,7.0,8.4,((9,.35),(5.4,-.12),(4,-.30),(2.6,-.45)))),Path(mk(8.2,.50,7.0,8.4,((9,.35),(5.6,.52),(4,.50),(3,.46)))),Path(mk(8.9,.50,7.1,8.5,((9,.35),(6,.92),(4.4,1.02),(3.4,1.12)))),Path(mk(6.2,.56,6.6,8.0,((9,.35),(4.6,.05),(3.4,-.25),(2.4,-.85),(1.8,-1.15))),stride=.40)]
        def frame(t):
            for i,a in enumerate(ac): p,h,w=W[i](t);a.at(t,p+(.02,),h,walk=w,yaw=.45*S5(t*.8+i)*sm(4.5,6.5,t),pit=-.10*sm(5,7,t))
            p,h,w=W[3](t);dg.at(t,p+(.02,),h*(1-sm(7.2,8.2,t)),.25*S5(t),0,walk=w,sc=1.1);camera((-.25+.3*t/DUR,-3.3,1.18),(.15,3.5,1.05),34,3.5,(0,4,1))
    elif SH in(12,18,19,20):
        fr=fire((0,-.35,0),.8 if SH!=20 else .35);Lt('SUN',(3,12,6.5) if SH==12 else (-3,12,7),(0,3,0),3.4,(1,.72,.45) if SH==12 else (1,.86,.66),.04);infill(24,(1,.80,.62))
        sp=((-1.02,.10,.80),(.02,.75,.0),(1.06,.10,-.80));ac=[Act(CAST[k],p[:2]+(0,),p[2],True) for k,p in zip('ABC',sp)];dg=Dog(True)
        if SH==18: BK,PL=beds(ac)
        def frame(t):
            fr(t);e=t/DUR;dg.at(t,(1.75,1.55,.0),-.5,.2*S5(t*.5),.08)
            if SH==12:
                k=sm(1.0,2.4,t)
                for i,a in enumerate(ac): a.at(t,yaw=0,pit=.10*(1-k)-.13*k+.03*S5(t*.9+i)+.03*S5(t*4)*voice(12,t,'A')*(i==0),op=voice(12,t,'A')*.85 if i==0 else 0.,smile=.35,mw=.42,R=blend('lap','dua',k,-1),L=blend('lap','dua',k,1),bl=(1-.45*sm(3,4.2,t)*(1-sm(10.5,11.5,t)))*(1-max(0,1-abs(((t+i)%4.1)-.11)/.11)),sway=.5)
                camera((-.95+1.9*e,-3.35+.12*S5(e*3.14),1.22),(0,.3,.62),36,3,(0,.2,.8))
            elif SH==18:
                for i,a in enumerate(ac):
                    T0=.7+i*.65;x,y,rz=sp[i];o=sm(T0-.2,T0+.5,t);w=sm(T0+.45,T0+1.75,t);tn=(.75,-.55,-.8)[i]*(1-sm(T0+.1,T0+1.2,t));st=sm(T0+2.0,T0+2.7,t)*(1-sm(T0+3.5,T0+4.3,t));q=sm(T0+.3,T0+.9,t)*(1-sm(T0+1.3,T0+1.9,t));s1='sleep2' if 1-w>.5 else 'lap'
                    P=lambda n,q_:pose(n,q_);Rr=P('sleep2',-1)*(1-q)*(1-w)+P('back',-1)*q+P('lap',-1)*max(0,w-q*w);Ll=P('sleep2',1)*(1-q)*(1-w)+P('fwd',1)*q+P('lap',1)*max(0,w-q*w);k_=1/max(.001,(1-q)*(1-w)+q+max(0,w-q*w));Rr*=k_;Ll*=k_
                    Rr=Rr*(1-st)+P('stretch' if i!=1 else 'eye',-1)*st;Ll=Ll*(1-(st if i!=1 else 0))+P('stretch',1)*(st if i!=1 else 0)
                    a.at(t,loc=(x,y,0),yaw=(.32*S5(t*1.1+i))*sm(4.6,5.6,t)+.25*tn*(1-w),pit=.22*q*(1-w)-.14*st+.05*(1-st)*w,bl=.07+.93*o*(1-.7*max(0,1-abs(t-T0-1.2)/.22)),lie=1-w,turn=tn,sit=1.,op=.85*sm(T0+2.05,T0+2.6,t)*(1-sm(T0+3.0,T0+3.4,t))*(i!=1),smile=.1 if t<T0+3.2 else .6,mw=.35,roll=.10*st*(1,-1,-1)[i],lean=.16*sm(T0+1.3,T0+1.75,t)*(1-sm(T0+1.75,T0+2.4,t)),R=Rr,L=Ll)
                    BK[i].at((x,y,0),rz,tn,w,S5(t*1.6+i)*(1-w));PL[i].location=(x-math.sin(rz)*.80*a.s,y+math.cos(rz)*.80*a.s,.09);PL[i].rotation_euler=(0,0,rz)
                camera((.45-.5*e,-3.5,1.42),(0,.35,.52),36,3,(0,.3,.6))
            elif SH==19:
                # 1-4 s question by A; 4-10 s answer by the others; 10-15 s all look up
                # quotes in the narration: 2.08-3.0 A asks; 5.64-8.16 B then C answer; 10.45-12.27 C; then all look up
                q=ges(t,1.75,3.1);b1=ges(t,5.45,8.0);c1=ges(t,8.9,10.2)*0;z=ges(t,10.2,12.4);u=sm(12.6,13.5,t);th=ges(t,3.7,5.0);w=WG;va,vb,vc=(voice(19,t,k) for k in 'ABC')
                ac[0].at(t,yaw=(.06+.24*S5(t*1.5)*q+.10*sm(5.4,6,t)*(1-sm(8.6,9.4,t))+.24*sm(10,10.6,t)+.06*S5(t*.8))*(1-u),pit=(-.05+.08*S5(t*7)*q+.07*sm(11.2,11.5,t)*S5(t*7)*(1-sm(12.3,12.6,t)))*(1-u)-.24*u,roll=.16*q-.08*th+.05*S5(t*1.2),op=va,smile=.35+.4*u,mw=.55,lean=.10*q-.04*u,side=.05*q,big=1+.07*q,R=pose('lap',-1)*(1-q)+pose('open',-1)*q+w*q*S5(t*7),L=pose('lap',1)*(1-q)+pose('open',1)*q+w*q*S5(t*7+.8))
                ac[1].at(t,yaw=(-.52*(1-sm(6.6,7.1,t))*(1-.35*b1)+.42*sm(6.6,7.1,t)*(1-sm(8.2,8.8,t))+.50*sm(9.9,10.4,t)+.08*S5(t*1.3)*b1)*(1-u),pit=(-.03+.07*S5(t*7.4)*b1+.10*th)*(1-u)-.26*u,roll=-.15*th+.12*b1,op=vb,smile=.45+.4*u,mw=.5,lean=.07*b1+.05*th,bl=.45 if .15<th<.0 else None,R=(pose('lap',-1)*(1-max(th,b1))+(pose('eye',-1)*.55+pose('chest',-1)*.45)*th*(1-b1)+pose('raise',-1)*b1)+w*b1*S5(t*7),L='lap')
                ac[2].at(t,yaw=(-.14-.30*(1-sm(9.6,10.2,t))+.20*S5(t*1.5)*z)*(1-u),pit=(-.03+.07*S5(t*6.6)*z-.08*z+.06*th)*(1-u)-.25*u,roll=-.13*c1+.10*z+.05*S5(t+2),op=vc,smile=.5+.35*u,mw=.55,lean=.08*c1+.04*z,side=-.04*c1,big=1+.05*c1,R=pose('lap',-1)*(1-z)+pose('chest',-1)*z,L=pose('lap',1)*(1-z)+pose('open',1)*z+w*z*S5(t*6.4))
                camera((-.50+.9*e,-3.35+.45*e,1.12),(0,.3,.70),38,2.8,(0,.2,.8))
            else:
                g=ges(t,5.4,8.0);k=sm(2.6,3.4,t);nd=sm(8.3,8.5,t)*(1-sm(9.3,9.6,t));hp=sm(1.2,1.7,t)*(1-sm(2.6,3.0,t))
                ac[0].at(t,(-.62,.05,0),.95,yaw=.05+.10*S5(t*1.4)*g,pit=.04+.07*S5(t*6.6)*g,roll=.10*g,op=voice(20,t,'A'),smile=.45,lean=.08*g,L=blend('lap','offer',k*(1-sm(10.2,11.2,t)),1),R=pose('chest',-1)*hp+pose('lap',-1)*(1-hp)*(1-g)+pose('raise',-1)*g+WG*g*S5(t*6.6));ac[1].at(t,(.42,.12,0),-.80,yaw=-.05,pit=.03+.13*sm(9.6,10.3,t)*(1-sm(12,12.8,t))+.10*S5(t*8)*nd,roll=-.08*g,smile=.55,happy=sm(12.6,12.9,t)*(1-sm(13.6,13.9,t)),lean=.05*g,R=blend('lap','offer',sm(7.4,8.3,t),-1),L='lap');ac[2].at(t,(1.35,.95,0),-.5,yaw=-.2,R='knee',L='knee')
                bpy.context.view_layer.update();pa=ac[0].D['mitt'][1].matrix_world@Vector((0,-.32,-.62));pb=ac[1].D['mitt'][0].matrix_world@Vector((0,-.32,-.62))
                for i,cn in enumerate(coins): p=pa.lerp(pb,sm(8.7+i*.12,9.5+i*.12,t));cn.location=(p.x+(i-1)*.022,p.y+.008*(i%2),p.z+.012+.010*i+.16*S5(3.1416*sm(8.7+i*.12,9.5+i*.12,t)));cn.rotation_euler=(.25*i,.12,i)
                camera((-.10+.12*e,-2.35+.35*e,1.05),(-.08,.05,.66),44,2.8,(-.05,-.15,.6))
        if SH==20:
            cm_,ct,cb=nt('silver');cb.inputs['Metallic'].default_value=1;cb.inputs['Roughness'].default_value=.28;cb.inputs['Base Color'].default_value=(.82,.82,.80,1);coins=[]
            for i in range(4): cn=cyl((0,0,0),(0,0,.010),.036,cm_,n=40);coins.append(cn)
            fr.root.location=(1.3,-.6,0);fr.light.energy=20
    else:
        sp=((-1.06,.02,0),(0,-.16,0),(1.06,.02,0));ac=[Act(CAST[k],p[:2]+(0,),p[2]) for k,p in zip('ABC',sp)];dg=Dog(True)
        for (x,y,_),c in zip(sp,('#2d4a3c','#2c3c5c','#5c2f26')): o=boxm((x,y+.10,.012),(1.02,2.15,.024),cloth(c,.6),.012)
        sun=Lt('SUN',(0,10,5),(0,3,0),4.4 if SH!=13 else .0,(1,.80,.54) if SH!=15 else (1,.50,.24),.02);bg=S.world.node_tree.nodes['Background'] if 'Background' in S.world.node_tree.nodes else next(n for n in S.world.node_tree.nodes if n.type=='BACKGROUND');fr=fire((1.9,1.6,0),.9) if SH==13 else None;infill(12 if SH==13 else 24,(1,.72,.5) if SH!=13 else (.55,.68,1))
        if SH==13: bg.inputs[1].default_value=.10
        BK,PL=beds(ac)
        for a in ac: next(n for n in a.D['ge'].node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs['Emission Strength'].default_value=1.1
        def frame(t):
            e=t/DUR
            for i,a in enumerate(ac):
                tn=(.75,-.55,-.8)[i];mv=sm(3.0,4.7,t) if SH==15 and i==0 else 0;tn=tn+(-.65-tn)*mv if not (SH==15 and i==0) else -.6+1.35*mv;br=S5(t*1.45+i*1.7);z=(.05,0,-.05)[i]
                a.at(t,lie=1.,turn=tn,bl=.10,happy=.62,R='sleep3',L='sleep3',yaw=-.45*tn,pit=.50+.012*br,roll=.02*br,rz=z,smile=.25,mw=.3);x,y,_=sp[i];BK[i].at((x,y,0),z,tn,0,br,cover=.13);PL[i].location=(x-math.sin(z)*.80*a.s,y+math.cos(z)*.80*a.s,.09);PL[i].rotation_euler=(0,0,z)
            dg.at(t,(.35,4.05,.03),3.1416 if SH!=16 else .25,.12*S5(t*.4),.12,bl=.35 if SH!=16 else None)
            if SH==13: fr(t);fr.light.energy=63*(1-.75*e);bg.inputs[1].default_value=.10-.05*e;camera((-.9+.5*e,-3.4,2.35-.15*e),(.05,.25,.2),34,4,(0,.1,.3))
            elif SH==14: a=-.95+.75*e;aim(sun,(12*S5(a),11,3.6+3.4*e),(0,3,0));camera((-.35,-3.45,1.95),(.2,1.3,.55),32,5,(0,.4,.4))
            elif SH==15: a=.25+.75*e;aim(sun,(12*S5(a),11,5.6-3.2*e),(0,3,0));camera((.35-.2*e,-3.45,1.95),(.2,1.3,.55),32,5,(0,.4,.4))
            else: aim(sun,(5,11,6),(0,3,0));camera((-.55+.35*e,1.55+.2*e,.55),(.33,4.0,.30),46,2.8,(.33,3.6,.35))
        if SH==16: Lt('AREA',(-1.2,1.4,1.6),(.3,3.8,.2),26,(1,.76,.55),1.2)
elif SH in(17,23,24):
    rk,gr=mound(SH==17);fg=lambda x,y:.05*noise2(np.asarray(x,float),np.asarray(y,float),1.5,4)
    field(fg,-40,40,-14,44,260,220,gr);hm=hills(smat('#a9825f',.95,.4,.6,.4,.25,SH==17),4,45,120,95,26);lf=smat('#5b8038',.7,9,.2,.01,.3,SH==17);tr=smat('#6b4a30',.9,12,.5,.02)
    T=tree(lf,tr,3);T.location=(-3.9,-2.7,0);T2=clone(T,(4.3,-2.4,0),2,1.05);clone(T,(-60,.5,0),1,1.3);clone(T,(8.2,1.5,0),4,1.35);av=lambda x,y,s:abs(x-.1)<1.0 and y>-6 or y>-1.6 and abs(x)<6;rocks(50,(-7,7,-7,-1),rk,(.05,.32),avoid=av)
    if SH==17:
        gm=smat('#7f9a4a',.8,9,.1,.01);grass(420,(-6,6,-8,-1),gm,fg,av,h=.2);FL=flowers(150,(-5,5,-7.5,-1.6),('#e8e2f2','#d95b6a','#e8b13c','#8a6fc4'),fg,av);bg,sk=world(24,215,.24);sun=Lt('SUN',(-6,-8,8),(0,0,1),3.4,(1,.9,.76),.04)
        sn=glow((1,1,1),.8);R_=np.random.default_rng(3).uniform(0,1,(420,4));SN=[ball((0,0,-9),.014,sn,(1,1,1),None,1) for _ in range(260)];lm=smat('#c8752a',.8,5,.1,.01,.4);LV=[]
        for k in range(110): o=poly('lv',np.array([(-.05,0,0),(0,-.03,.01),(.05,0,0),(0,.03,.01)]),np.array([(0,1,2,3)]),lm);LV.append(o)
        GC=[('#d9d2c4','#8b8f7a','#b9b7a4'),('#a9ab62','#79a848','#7fae4a'),('#c9b064','#4f8034','#9aa04a'),('#bd8f58','#c9702a','#b08a48')]
        def frame(t):
            u=t/DUR*4;i=min(3,int(u));k=sm(.62,1.0,u-i) if i<3 else 0;j=min(3,i+1);snow=(1-sm(.62,1.0,u)) ;fl=sm(.9,1.5,u)*(1-sm(2.6,3.1,u))
            for m,q in((gr,0),(lf,1),(gm,2)): setc(m,mixc(GC[i][q],GC[j][q],k))
            for m in(gr,lf,rk,hm.data.materials[0]): sets(m,snow)
            for n_,o in enumerate(FL): o.scale=(max(.001,min(1,fl*1.4-(n_%7)*.06)),)*3
            sun.data.color=[(.86,.92,1),(1,.92,.78),(1,.88,.66),(1,.72,.44)][i] if k==0 else [a+(b-a)*k for a,b in zip([(.86,.92,1),(1,.92,.78),(1,.88,.66),(1,.72,.44)][i],[(.86,.92,1),(1,.92,.78),(1,.88,.66),(1,.72,.44)][j])]
            for n_,o in enumerate(SN): a,b,c_,d=R_[n_];o.location=(-4.5+9*a+.18*S5(t*1.3+d*6),-8+7*b,((c_-t*.22*(.8+.4*d))%1)*4.4 if snow>.25 else -9)
            au=sm(2.75,3.0,u)
            for n_,o in enumerate(LV): a,b,c_,d=R_[n_+260];o.location=(-4.5+9*a+.4*S5(t*1.5+d*6),-7.5+6*b,((c_-t*.17*(.8+.4*d))%1)*3.6 if au>.3 else -9);o.rotation_euler=(t*2+d*6,t*1.6*d,a*6)
            camera((.25,-10.2,1.75),(.1,0,1.25),38,8,(0,-1,1))
    elif SH==23:
        bg,sk=world(5,60,.34);Lt('SUN',(-7,-3.5,3.6),(0,-1,.8),3.4,(1,.60,.32),.04);Lt('AREA',(4,-9,4),(0,-3,1),160,(1,.74,.55),4);ac=[Act(CAST[k],p,rz) for k,p,rz in zip('ABC',((-.68,-2.35,0),(.10,-2.6,0),(.88,-2.3,0)),(.1,0,-.1))]
        base=[Act(o,(0,0,-60)) for o in TOWN];
        for b in base: b.at(0,(0,0,-60))
        bpy.context.view_layer.update();r=random.Random(5);C=[]
        for k in range(26):
            a=-1.35+2.7*(k%13)/12+r.uniform(-.06,.06);R0=3.4+1.15*(k//13)+r.uniform(-.15,.15);x,y=.1+math.sin(a)*R0*1.12,-1.6-math.cos(a)*R0*.92;x+=math.copysign(.85*max(0,1-abs(x-.1)/1.9),x-.1);rz=math.atan2(-(x-.1),-(-1.5-y)*-1) if 0 else math.atan2(x-.1,-(y+1.5))+3.1416;C.append((crowd(base[r.randrange(6)].D,(x,y,0),rz,r.uniform(.9,1.04)),x,y,rz,r.uniform(0,6)))
        def frame(t):
            for i,a in enumerate(ac): a.at(t,yaw=(.3,0,-.3)[i]*S5(t*.6+i),pit=-.1*sm(8,9.5,t),L='bag' if i==1 else blend('rest','chest',sm(2+i,3.2+i,t),1))
            for g,x,y,rz,p in C: g.rotation_euler=(.03*S5(t*.8+p)+.05*sm(3+p*.4,4+p*.4,t),.02*S5(t*.7+p*2),rz+.05*S5(t*.5+p))
            e=t/DUR;camera((-1.6+2.4*e,-12.4+.8*e,3.5),(.1,-.4,1.15),36,5,(0,-2.5,1))
    else:
        night(.95);Lt('SUN',(-5,-6,9),(0,0,0),.55,(.50,.64,1),.03);Lt('AREA',(-4,-9,4),(1.2,-4,1),45,(.45,.58,1),4)
        d=Lt('POINT',(.1,.4,.75),(0,0,0),190,(1,.50,.18),.25);Lt('AREA',(3.2,-8.6,2.2),(.5,-4.3,1),150,(1,.76,.52),2.2);Lt('AREA',(.1,-1.9,1.3),(.1,-4.4,1.1),60,(1,.50,.18),1.4);moon=moonrise((12.5,60,21.5));T.location=(-40,-1.2,0);T2.location=(5.0,-2.2,0)
        setc(gr,lin('#a08a6e'));dg=Dog();ac=[Act(CAST[k],p,rz) for k,p,rz in zip('ABC',((-.92,-4.35,0),(.08,-4.75,0),(1.10,-4.35,0)),(.12,0,-.14))]
        def frame(t):
            for i,a in enumerate(ac):
                w=0 if t<5 else sm(5.3+i*.25,6.1+i*.25,t);yaw=(.10,0,-.12)[i]+.10*S5(t*.7+i*2);R=blend(('chest','rest','rest')[i],'raise',w,1);R[6:9]+=0
                if w>0: R[3]+=.045*w*S5(t*7+i);R[6]+=.35*w*S5(t*7+i)
                L=('rest','bag','chest')[i];tl=sm(1.0+i*.15,1.9+i*.15,t)*(1-sm(3.4,4.2,t))
                a.at(t+i*.7,yaw=yaw,pit=-.06+.03*S5(t*.9+i),roll=(.04,0,-.04)[i]+(.13,-.12,.12)[i]*tl,R=R,L=L,smile=.75,mw=.55)
            dg.at(t,(-1.62,-4.75,0),.35,.15+.2*S5(t*.8),.02);d.data.energy=190*(1+.06*S5(t*6)+.04*S5(t*11.3))
            e=t/9.;camera((-.35-.1*e,-10.6+.5*e,1.05),(-.25,0,1.62),38,9,(0,-4.4,1))
elif SH==22:
    street(True);day()
    boxm((-.05,.10,.42),(1.7,.62,.84),wood,.03);boxm((-.05,.10,.86),(1.82,.74,.06),plain('#8a5a35',.6,8,.4),.02)
    for x,s_,c in((-.72,.34,'#a8552f'),(.66,.40,'#5f7a86')): o=lathe('pot',[(0,.12,1),(.08,.2,1),(.3,.27,1),(.5,.17,1),(.56,.12,1),(.62,.15,1),(.64,.13,1)],plain(c,.7,14,.35),na=64,nz=60,yr=1,thick=.015);o.location=(x,.22,.89);o.scale=(s_,)*3
    br=plain('#c98a45',.75,9,.5,.35,.02)
    for x,y in((-.42,.02),(-.30,.16),(-.50,.20)): ball((x,y,.94),.10,br,(1.25,1,.55),None,4)
    M=Act(dict(TOWN[0],cloak='#6b3f66',hatc='#efe6d2',belt='#4b2f1c'),(.0,.78,0),.0,scale=1.06);B=Act(CAST['B'],(.92,-.32,0),-1.9);X=[Act(TOWN[2],(-1.05,1.5,0),.5),Act(TOWN[3],(1.0,2.2,0),-.4)]
    cm_,ct,cb=nt('silver');cb.inputs['Metallic'].default_value=1;cb.inputs['Roughness'].default_value=.26;cb.inputs['Base Color'].default_value=(.82,.82,.80,1);cn=cyl((0,0,-.006),(0,0,.006),.050,cm_,n=48)
    def frame(t):
        k=sm(.8,2.2,t);s_=sm(3.4,4.0,t);H_=np.array([.275,-.12,.86,.10,-.36,1.02,-.6*-1*0+.35,-.05,.95,0,1,.1]);M.at(t,yaw=.0+.32*sm(5,6,t),pit=.24*k*(1-s_)-.02*s_,op=.55*s_*(1-sm(4.8,5.3,t)),smile=-.1,mw=.25,lean=.08*k*(1-s_)-.07*s_,sq=-.02*s_,big=1+.12*s_,bl=1.*(1-max(0,1-abs(((t+1.4)%3.6)-.11)/.11)),R=blend('rest','rest',0,-1)*(1-k)+H_*k,L=blend('rest','raise',s_*(1-sm(6,7,t)),1))
        B.at(t,yaw=-.15-.1*s_,pit=.02,roll=.08*s_,L='bag');X[0].at(t,yaw=.35*sm(4.4,5.4,t));X[1].at(t,yaw=-.45*sm(5,6,t));bpy.context.view_layer.update();p=M.D['mitt'][0].matrix_world@Vector((0,.0,-1.02));cn.location=p+Vector((0,-.02,.02));cn.rotation_euler=(1.35,.25*S5(t*1.6),0)
        e=t/DUR;camera((-.42+.25*e,-2.55+.3*e,1.42),(.18,.35,1.10),42,2.8,(0,.45,1.2))
elif SH==25:
    rk=smat('#a07a5a',.93,2.2,.8,.05,.28);sd=smat('#e0b878',.95,60,.5,.006,.12)
    def fn(P): return -(ell(P,(0,-.6,.9),(2.2,2.6,1.7))+.30*noise3(P,1.0,12,4)+.05*np.abs(noise3(P,.3,8,2)))
    v,f=iso(fn,(-2.8,-3.4,-.3),(2.8,2.6,2.9),140);poly('cv',v,f,rk);field(lambda x,y:.03*noise2(x,y,.7,4),-3,3,-4,3,120,120,smat('#c79c6b',.95,8,.5,.03))
    v,f=iso(lambda P:ell(P,(0,.35,0),(.42,.75,.20))+.10*noise3(P,.42,6,3),(-.9,-.7,-.5),(.9,1.6,.5),90);o=poly('ledge',v,f,rk);o.location=(0,.55,1.52);rocks(26,(-1.6,1.6,-1.0,1.4),rk,(.03,.16),avoid=lambda x,y,s:math.hypot(x,y-.12)<.62)
    pile=poly('pile',np.zeros((64*40,3)),np.array([(i*64+j,(i+1)*64+j,(i+1)*64+(j+1)%64,i*64+(j+1)%64) for i in range(39) for j in range(64)]),sd);aa=np.tile(np.arange(64)/64*6.2832,40);uu=np.repeat(np.arange(40)/39,64);wb=1+.05*np.sin(aa*3+1)+.03*np.sin(aa*7)
    gb=ball((0,0,-9),.006,sd,(1,1,1),None,1);R_=np.random.default_rng(3).uniform(-1,1,(520,4));GR=[inst(gb,(0,0,-9)) for _ in range(520)];cyl((0,-.02+.12,.1),(0,-.02+.12,1.44),.006,sd,.009,12)
    bg,sk=world(6,200,.10);sun=Lt('SPOT',(-1,-1.8,1.3),(0,.1,.5),240,WARM,.12);sun.data.spot_size=.9;sun.data.spot_blend=.8;fl=Lt('AREA',(.95,-1.75,1.3),(0,0,.6),16,(.8,.85,1),.8);Lt('AREA',(.95,.7,1.6),(0,.2,.4),14,RIM,.5)
    def frame(t):
        e=t/DUR;Hh=.20+.20*e;Rr=.36+.26*e;z=Hh*((1-uu)**1.0)*(1-.25*np.exp(-(uu/.12)**2)*0);z=Hh*(np.sqrt((1-uu)**2+.004)-.063)/.94;pile.data.vertices.foreach_set('co',np.column_stack([np.cos(aa)*uu*Rr*wb,.10+np.sin(aa)*uu*Rr*wb,z+.01]).astype('f4').ravel());pile.data.update();pile.data.shade_smooth()
        for i,g in enumerate(GR):
            a,b,c_,d=R_[i];p=((c_+1)/2+t*1.25)%1
            if i<330: z_=1.44-(1.44-Hh)*p*p;g.location=(a*.012*(1+p),.10+b*.012*(1+p),z_)
            else: q=p*Rr*.9;an=d*3.1416;g.location=(math.cos(an)*q,.10+math.sin(an)*q,Hh*(1-q/Rr)+.012)
        s_=t*1.35;w=.5+.5*S5(s_);sun.location=(-1.05+2.1*((t*.17)%1),-1.75,.85+.65*S5(((t*.17)%1)*3.1416));sun.rotation_euler=(Vector((0,.1,.5))-sun.location).to_track_quat('-Z','Y').to_euler();sun.data.energy=150*S5(((t*.17)%1)*3.1416)**.8+8;fl.data.energy=16+6*(1-S5(((t*.17)%1)*3.1416));camera((.28-.5*e,-2.15+.35*e,.86),(0,.12,.62-.08*e),46,3.2,(0,.1,.6))
elif SH==26:
    px=lambda y:.9*np.sin(np.asarray(y,float)*.22);H=lambda x,y:.10*noise2(np.asarray(x,float),np.asarray(y,float),4,4)*np.clip(np.abs(np.asarray(x,float)-px(y))-.7,0,1)+.05*np.clip(np.abs(np.asarray(x,float)-px(y))-.6,0,1)
    gm=smat('#6f9a42',.85,6,.4,.03,.25);field(H,-24,24,-8,44,220,240,gm);av=lambda x,y,s:abs(x-px(y))<.68
    st=smat('#cdb592',.85,4,.5,.02,.2);r=random.Random(3)
    for k in range(46): y=-4+k*.62;v=boxm((float(px(y))+r.uniform(-.06,.06),y,.02),(1.15+r.uniform(-.12,.12),.54,.08),st,.035);v.rotation_euler=(0,0,-math.atan(.2*math.cos(y*.22))+r.uniform(-.06,.06))
    grass(1500,(-5,5,-4,16),smat('#7fae4a',.75,9,.1,.01,.3),H,av,h=.22);flowers(330,(-4.2,4.2,-3.4,14),('#f3eef8','#dd5d6e','#efb93e','#8f74cc','#f0945a'),H,av,h=(.14,.34));T=tree(smat('#5d8f3a',.7,9,.2,.01,.3),smat('#6b4a30'),3)
    for i,(x,y,s_) in enumerate(((-3.6,3,1.2),(3.9,5,1.3),(-4.3,8,1.5),(4.6,10.5,1.5),(-3.6,13.5,1.4),(5.,16,1.7),(-6,18,1.8),(1.2,24,1.8),(-1.8,27,2.),(-7,5,1.6),(7.4,7,1.6))): clone(T,(x,y,float(H(x,y))-.05),i*1.3,s_)
    T.location=(0,0,-90);hills(smat('#8f9a78',.95,.5,.5,.4),4,50,120);world(12,150,.36);Lt('SUN',(6,9,7),(0,4,0),4.2,(1,.80,.54),.03);Lt('AREA',(-3,-5,5),(0,2,1),90,(1,.86,.72),4);bt=[]
    for i,c in enumerate(('#e8862e','#5a8fd0','#f0d24a','#e2668a')):
        g=empty();m=smat(c,.6,20,.1,.002);w_=[]
        for q in(-1,1): e_=empty((0,0,0),g);V=np.array([(0,-.01,0),(q*.05,-.055,0),(q*.085,-.045,0),(q*.075,.0,0),(q*.05,.05,0),(q*.02,.05,0),(0,.02,0)]);poly('wing',V,np.array([[0,1,2,3],[0,3,4,4],[0,4,5,6]])[:1],m,par=e_);poly('wing2',V,np.array([(0,3,4,5),]),m,par=e_);w_.append(e_)
        ball((0,0,0),.009,plain('#2a1c14'),(1,4.2,1),g,2);bt.append((g,w_))
    def frame(t):
        e=t/DUR;y=-3.6+3.4*e;x=float(px(y))
        for i,(g,w_) in enumerate(bt):
            g.location=(x+(-.75,.8,-.35,.45)[i]+.35*S5(t*.7+i*2),y+2.2+i*.6+.4*S5(t*.5+i),.72+.18*i+.14*S5(t*1.7+i));g.rotation_euler=(.25,0,.8*S5(t*.6+i)+i)
            for q,o in zip((-1,1),w_): o.rotation_euler=(0,-q*(.35+.8*S5(t*15+i)),0)
        camera((x,y,.98+.012*S5(t*3.4)),(float(px(y+5)),y+5,.86),32,4,(x,y+3,.6))
r=S.render;r.engine='CYCLES';cy=S.cycles;cy.device='CPU';cy.samples=int(os.environ.get('SPP',4));cy.use_adaptive_sampling=True;cy.adaptive_threshold=.05;cy.max_bounces=4;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.denoising_prefilter='FAST';cy.seed=3
r.resolution_x=int(os.environ.get('W',960));r.resolution_y=r.resolution_x*9//16;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.08;r.image_settings.file_format='PNG';r.use_persistent_data=True;r.threads_mode='FIXED';r.threads=int(os.environ.get('TH',2))
FPS=float(os.environ.get('FPS',12));D_='nend'
finish(SH);cy.use_light_tree=False;cy.max_bounces=3;cy.diffuse_bounces=2;cy.glossy_bounces=1;cy.transmission_bounces=1;cy.transparent_max_bounces=4
if A[1]=='steps':
    import pickle;LOGGING[0]=True;C_=[];ids={}
    for q in range(int(DUR*50)):
        i0=len(LOG);frame(q/50);C_.append((q/50,tuple(co.location),tuple(co.matrix_world.to_3x3().col[0])))
    pickle.dump(([(t,ids.setdefault(k,len(ids)),*r_) for t,k,*r_ in LOG],C_),open(f'steps_{SH:02d}.pkl','wb'));print('logged',len(LOG));sys.exit()
if A[1]=='still': lst=[(f'st_{SH:02d}_{i}.png',float(t)) for i,t in enumerate(A[2:])]
else: os.makedirs(D_,exist_ok=True);n=int(round(DUR*FPS))+1;CUT=json.load(open('cut.json')).get(str(SH),[0,DUR]) if False else [0,DUR];lst=[(f'{D_}/{i:04d}.png',i/FPS) for i in range(int(A[2]),n,int(A[3])) if CUT[0]-1.01/FPS<=i/FPS<=CUT[1]+1.01/FPS]
if os.environ.get('EDGE'): r.use_border=True;r.use_crop_to_border=False;r.border_min_x=0;r.border_max_x=.05;r.border_min_y=.45;r.border_max_y=.80
_c0=camera;_fr=[None]
FRAME={1:'bl br tr',3:'bl br',9:'bl br tl',10:'bl br',17:'',23:'bl br',26:'bl br tl tr',27:'bl br',4:'bl br',5:'br',6:'bl br',7:'bl br',21:'bl br'}.get(SH,'')
for fn,t in lst:
    if A[1]!='still' and os.path.exists(fn): continue
    t0=time.time();frame(t);_fr[0]=_fr[0] or (FRAME and frame_leaves(FRAME));r.filepath=os.path.abspath(fn)[:-4]+'_t.png';bpy.ops.render.render(write_still=True);os.replace(r.filepath,fn);print('F',fn,round(time.time()-t0,1),flush=True)
print('part done')
