if A[1]=='steps': Sea.at=lambda s,t:None
SAN='#d8b088'
def beach(y0=2.,near=4.,c=(0,5),amp=.6,slope=.055,hgt=.9,x=60,yb=-16,sand='#c9a873',n=(300,300),**k):
    H=shore(y0=y0,slope=slope,hgt=hgt);gr=smat(sand,.95,3,.5,.05,.2);nx,ny=300,220;field(H,-x,x,yb,y0+20,nx,ny,gr);return H,Sea(c,near,900,n,y0=y0-2.5,amp=amp,H=H,**k),gr
def warm(e=3.4,p=(-7,-5,4.5),col=(1,.70,.44),f=0.,fp=(3,-7,4)):
    Lt('SUN',p,(0,0,0),e,col,.05)
    if f: Lt('AREA',fp,(0,0,1),f,(1,.84,.70),4.)
def crag(loc,s=(1.6,1.1,.7),seed=3,mat=None,flat=.55,n=80):
    v,f=iso(lambda P:smax(ell(P,(0,0,0),s)+.10*noise3(P,.9,seed,3)*min(s),P[...,2]-s[2]*flat,.10),tuple(-q*1.35 for q in s),tuple(q*1.35 for q in s),n);o=poly('crag',v,f,mat or smat('#a07a5a',.95,1.6,.6,.08,.25));o.location=loc;return o
if SH==402:
    PH=hzc('dawn');sky('dawn',k=1.,az=12);SE=Sea((0,2),5.,900,(330,330),amp=.95,deep='#1c4f72',shal='#5fa6ae',**PH);warm(1.5,(3,14,2.4),(1,.56,.30));Lt('AREA',(-6,-9,6),(0,0,1),420,(.70,.72,1),6.);B=Boat();SE.boats=[B];A1=onboat(sailor(sit=True),B);HL=Star((34,200,3.5),36,(1,.55,.25),.9)
    def frame(t): e=t/DUR;B.at(t,-.3+.5*e,3.2+1.2*e,2.75,SE);B.sail(t);SE.at(t);A1.at(t,(0,.95,.40),0.);HL.at(t);camera((-1.0+1.0*e,-10.5+2.2*e,2.7-.3*e),(.0,3,1.0),33,11,(0,3.4,1))
elif SH==403:
    sky('dusk',k=1.25,az=-35);hzall(PALS['dusk'][0][1],1.);sandy(6,H=lambda x,y:.04*noise2(np.asarray(x,float),np.asarray(y,float),1.7,4),amb=0,hy=48,col='#c79c6b',hc='#a47c5e');warm(1.7,(-7,2,3.6),(1,.60,.36));Lt('AREA',(3,-7,4),(0,1,.8),230,(.86,.80,1),4.);[palm((x,y,0),4.5,i,1.15) for i,(x,y) in enumerate(((-5.6,9),(5.2,10),(8,8.4)))]
    NM=mus((-1.95,-.25,1.10),.92,150);C=[Act(o,sit=True) for o in TOWN[:6]+[SON]];A_=[(-.75+.95*i-.12*(i%2),1.15+.10*i,) for i in range(4)]+[(.0,2.35),(1.1,2.55),(2.35,1.95)];[boxm((x,y,.03),(.92,.72,.05),cloth(c,1.6),.02) for (x,y),c in zip(A_,('#7c2f2c','#27506a','#8a6a3a','#5c3f6e','#3f7466','#a8573f','#4a4f63'))]
    def frame(t):
        e=t/DUR;NM.at(t)
        for i,(a,(x,y)) in enumerate(zip(C,A_)):
            rz=math.atan2(-1.95-x,-(-.25-y))*.72;q=ges(t,3.3,6.0) if i==1 else 0;nd=.13*max(0,S5((t-6.4-.12*i)*3.4))*(sm(6.4,6.8,t)-sm(8.0,8.6,t))
            a.at(t,(x,y,.06),rz,yaw=.10*S5(t*.6+i*2),pit=.02+nd,smile=.35,op=.45*q*abs(S5(t*7)),R=blend('knee','open',q,-1),L='knee')
        camera((-.45+.5*e,-5.3+.35*e,1.75-.1*e),(.02,1.2,.75),34,7,(.4,1.3,.7))
elif SH==404:
    H=lambda x,y:np.where(1,1.25-np.hypot(np.asarray(x,float)*1.0-.10*(np.asarray(y,float)-9)+.9*np.sin(np.asarray(y,float)*.33),np.minimum(np.asarray(y,float)-9.,0)*1.05)*.52*np.clip(9./np.maximum(np.asarray(y,float),4.),.25,1.6)+.16*noise2(np.asarray(x,float),np.asarray(y,float),2.6,5,3),0)
    TWO[0]='#1c4a86';world(16,230,.46);warm(3.8,(-7,-3,6));gr=smat('#c9a873',.95,3,.5,.05,.2);field(H,-22,22,2,60,260,260,gr);bd=lambda X,Y:1.1*np.sin(Y*.23+.4)+.45*np.sin(Y*.71)+.35*noise2(X,Y,3.,7,3)
    SE=Sea((0,-1),9.,900,(330,330),amp=.55,H=H,deep='#3aa39a',shal='#9fdcc4',two=lambda X,Y:np.clip((X-bd(X,Y))/.9*.5+.5,0,1));rocks(44,(-7,7,5,24),smat('#a07a5a',.95),(.15,.7),H,avoid=lambda x,y,s:float(H(x,y))<.0,seed=6);rocks(16,(-2.2,2.2,1.5,8),smat('#8d7058',.95),(.15,.5),lambda x,y:-.12,seed=9);grass(140,(-5,5,11,26),smat('#7f9a4a',.8,9,.1,.01),H,lambda x,y,s:float(H(x,y))<.7,h=.35)
    JF=lambda t,X,Y,Z,fo:(Z+.05*np.exp(-((X-bd(X,Y))/.35)**2)*np.sin(Y*2.2+t*1.6),np.maximum(fo,(.80+.15*np.sin(Y*1.3+t*.8))*np.exp(-((X-bd(X,Y)-.10*np.sin(Y*1.9+t*.7))/.22)**2)*(Y<8)));SE.dents=[JF];B0=Bird(1.);BI=[B0]+[Bird(.9,B0) for _ in range(3)]
    def frame(t):
        e=t/DUR;SE.at(t);[b.at(t,(-4+1.6*i+1.1*t,1.5+.8*(i%2)+.5*i,5.2+.2*S5(t+i)),1.6+.1*i,roll=.1) for i,b in enumerate(BI)];camera((.8-1.2*e,-11.5+2.6*e,9.5+.8*e),(.0,4.0+.6*e,0),31,16,(0,2,0))
elif SH==405:
    world(10,230,.40);warm(3.7,(-7,-4,5));H,SE,gr=beach(y0=.9,near=1.5,c=(.6,3.0),amp=.42,slope=.12,hgt=.55,n=(330,330));rk=smat('#a07a5a',.95,1.6,.6,.08,.25);crag((-.55,1.15,.30),(1.45,.95,.72),3,rk,.5);crag((-2.6,2.0,.15),(1.0,.8,.6),5,rk,.6);crag((3.3,1.2,.0),(.9,.7,.5),6,rk,.6);rocks(16,(-5,5,-1.2,1.6),rk,(.05,.22),H,avoid=lambda x,y,s:abs(x)<1.7);BK=basket(.27,.20);BK.location=(-.62,1.05,.655);BK.rotation_euler=(.0,.10,.6);cl=cloth('#e6d3b0',1.6);v,f=iso(lambda P:np.maximum(np.abs(P[...,0])/.17,np.abs(P[...,1])/.17)**4+(np.abs(P[...,2])/.03)**2-1+.25*noise3(P,.12,4,2),(-.24,-.24,-.07),(.24,.24,.07),60);poly('nap',v,f,cl,par=BK).location=(.03,.02,.165)
    FI=Fish(.46);DR=Drops(34);T0,T1=2.5,3.35;P0=Vector((-.60,1.05,.88));PM=Vector((.02,1.45,1.28));P1=Vector((.62,2.05,.02));V2=Vector((.42,.62,0)).normalized()
    def dent(t,X,Y,Z,fo):
        d=t-T1
        if d<0: return Z,fo
        L_=1.15*d*(1-.05*d);a=(X-P1.x)*V2.x+(Y-P1.y)*V2.y;b=-(X-P1.x)*V2.y+(Y-P1.y)*V2.x;w=.11+.012*np.maximum(a,0);k=1/(1+np.exp(-(a+.08)/.05))/(1+np.exp((a-L_)/.07));g=np.exp(-(b/w)**2)*k;r=np.exp(-((np.abs(b)-w*1.45)/(w*.38))**2)*k;return Z*(1-.7*g)-.115*g+.030*r,np.maximum(fo,.50*r)
    SE.dents=[dent,ripple((P1.x,P1.y),T1,.05)]
    def frame(t):
        e=t/DUR;SE.at(t);u=(t-T0)/(T1-T0);w=max(0,S5((t-.9)*9))*(sm(.9,1.1,t)-sm(1.9,2.1,t))
        if u<0: FI.at(t,(-.62,1.05,.855+.03*w),.55,pit=.05,roll=.25*S5(t*13)*(sm(.9,1.1,t)*(1-sm(1.9,2.1,t))),wag=.25+.9*sm(.9,1.3,t))
        elif u<1: p=P0*(1-u)**2+PM*2*u*(1-u)+P1*u*u;FI.at(t,p,2.5,pit=-.75+1.65*u,wag=1.1,sp=16)
        else: d=1.15*(t-T1);p=P1+V2*d;FI.at(t,(p.x,p.y,-.085),math.atan2(V2.x,-V2.y),pit=.0,wag=.9,sp=10)
        for q in BK.children: pass
        BK.rotation_euler=(.02*w,.10+.05*w,.6);splash(DR,t,T1,(P1.x,P1.y,.02),3,1.15);k=sm(2.3,4.2,t);camera((1.05+.45*k,-1.75+.45*k,1.42+.38*k),(-.42+1.10*k,1.25+1.15*k,.78-.66*k),40-3*k,4.5,(-.6+1.2*k,1.05+1.0*k,.8-.7*k))
elif SH in(406,407,408,414,417,422):
    NM,NK=mus((0,0,-9)),khi((0,0,-9))
    if SH==406:
        PH=hzc('dusk',.8);sky('dusk',k=.80,az=20,glow_=.55);hzall(PALS['dusk'][0][1],1.1);H,SE,gr=beach(y0=2.6,near=4.,c=(0,5),amp=.5,deep='#1d4866',shal='#6fb0ac',**PH);warm(1.25,(5,10,3.),(1,.55,.32));Lt('AREA',(-3,-7,4),(0,1,.8),190,(.74,.76,1),4.);rk=smat('#a07a5a',.95,1.6,.6,.08,.25);crag((1.75,2.0,.45),(1.55,1.0,1.15),3,rk,.75);crag((3.3,2.7,.3),(1.1,.9,1.6),5,rk,.8);crag((.35,2.5,.25),(.6,.5,.35),7,rk,.6);rocks(22,(-7,7,-2,2.6),rk,(.05,.28),H,avoid=lambda x,y,s:abs(x)<3. and y<1.4);BK=basket(.24,.19);BK.location=(.33,2.45,.40);GS=Sway(60,(-6,6,-.4,2.0),H,lambda x,y:abs(x-.1)<2.2 and y<1.6,h=.42)
        def frame(t): e=t/DUR;SE.at(t);GS.at(t);k=sm(.0,4.6,t);NK.at(t,(1.55,.75,1.45),r=.86);NM.at(t,(-4.3+3.25*k,.35+.25*k,1.40+.05*S5(t*2)),r=.80);camera((-.6+.5*e,-5.4+.5*e,1.75),(.1,1.2,1.30),34,8,(.2,1.0,1.2))
    elif SH==407:
        sky('dusk',k=1.15,az=-25);hzall(PALS['dusk'][0][1],1.);H=lambda x,y:.07*noise2(np.asarray(x,float),np.asarray(y,float),2.2,4)+.35*np.exp(-((np.asarray(y,float)-3.2)/2.2)**2);gr=smat('#8f9a5e',.95,3,.5,.05,.22);field(H,-60,60,-16,60,260,200,gr);hills(smat('#a47c5e',.95,.4,.6,.4,.25),6,38,105,110,24);warm(1.4,(-7,6,3.2),(1,.56,.32));Lt('AREA',(2,-7,4),(0,1,.8),170,(.76,.78,1),4.);T=tree(smat('#5f8a3c',.7,4,.2,.02,.3),smat('#6b4a30'),4);T.location=(3.9,5.2,.3);GS=Sway(620,(-6.5,6.5,-1.7,7.5),H,lambda x,y:abs(x)<1.75 and -.6<y<1.1,h=.62);flowers(46,(-5,5,-1.4,4),('#f3d06a','#ffffff'),H,lambda x,y,s:abs(x)<1.7 and y<1.2,h=(.18,.36))
        def frame(t): e=t/DUR;GS.at(t,1.1);NM.at(t,(-.80,.45,1.10),r=.80);NK.at(t,(.80,.45,1.16),r=.86,a=.92+.08*S5(t*2.2));camera((-.5+1.0*e,-4.7+.35*e,1.20),(0,.9,1.12),35,5,(0,.4,1.1))
    elif SH==408:
        PH=hzc('dusk',.8);sky('dusk',k=.80,az=14,glow_=.6);hzall(PALS['dusk'][0][1],1.1);H,SE,gr=beach(y0=2.4,near=5.,c=(0,5),amp=.62,deep='#1d4866',shal='#6fb0ac',**PH);warm(1.35,(4,12,3.),(1,.55,.32));Lt('AREA',(-3,-8,5),(0,1,.8),230,(.74,.76,1),5.);rk=smat('#a07a5a',.95,1.6,.6,.08,.25);rocks(34,(-11,11,-3,3.2),rk,(.06,.42),H,avoid=lambda x,y,s:-.7<y<1.9);GS=Sway(150,(-10,10,-2.6,-.9),H,h=.5);HL=Star((48,200,3.),34,(1,.50,.22),.8)
        def frame(t): e=t/DUR;SE.at(t);GS.at(t);HL.at(t);x=-2.6+5.0*e;NM.at(t,(x-.85,.75,1.10+.05*S5(t*2.)),r=.76);NK.at(t,(x+.85,.90,1.16+.05*S5(t*2.+1)),r=.82);camera((-1.3+2.8*e,-6.2,1.9),(-1.5+3.4*e,1.6,1.05),34,9,(x,.8,1.1))
    elif SH==414:
        sky('dusk',k=1.15,az=30);hzall(PALS['dusk'][0][1],1.);H=lambda x,y:.10*noise2(np.asarray(x,float),np.asarray(y,float),1.5,4)+.9*np.clip((np.abs(np.asarray(x,float)-.5*np.sin(np.asarray(y,float)*.35))-2.4)/3.,0,1)**1.5;sandy(8,H=H,amb=0,col='#b08d6e',hy=36,hc='#a47c5e');warm(1.4,(6,7,3.2),(1,.56,.32));Lt('AREA',(-2,-7,4),(0,1,.8),190,(.76,.78,1),4.);rk=smat('#a07a5a',.95,1.6,.6,.08,.25);rocks(120,(-6,6,-3,14),rk,(.04,.42),H,avoid=lambda x,y,s:abs(x-.5*math.sin(y*.35))<1.75 and s>.07,seed=5);crag((-4.4,5.6,.7),(1.5,1.3,2.0),3,rk,.8);crag((4.6,7,.7),(1.7,1.4,2.4),5,rk,.8)
        def frame(t): e=t/DUR;NM.at(t,(-1.30-.10*e,.7+.3*e,1.05),r=.78);NK.at(t,(1.30+.10*e,1.7+.3*e,1.16),r=.82);camera((.3-.3*e,-4.8+.3*e,1.65),(.0,1.6,1.0),34,7,(0,1.0,1))
    elif SH==417:
        PH=hzc('dusk',.85);sky('dusk',k=.85,az=0,glow_=.8);hzall(PALS['dusk'][0][1],1.2);H,SE,gr=beach(y0=2.6,near=5.,c=(0,6),amp=.5,deep='#22486a',shal='#7ab0ac',**PH);warm(1.9,(0,14,2.2),(1,.50,.26));Lt('AREA',(-2,-8,5),(0,1,.8),150,(.74,.74,1),5.);SU=ball((0,300,17),11,emat((1,.42,.13),4.),(1,1,1),None,4);SU.visible_shadow=False;HL=Star((0,302,17),70,(1,.45,.18),1.0);rocks(22,(-9,9,-2,3.),smat('#8d6a50',.95),(.06,.4),H,avoid=lambda x,y,s:abs(x)<2.6);GS=Sway(70,(-7,7,-1.4,1.2),H,lambda x,y:abs(x)<2.4,h=.5)
        def frame(t): e=t/DUR;SE.at(t);GS.at(t);HL.at(t);SU.location.z=16-9*e;HL.loc.z=16-9*e;NM.at(t,(-1.55,.9,1.10),r=.80);NK.at(t,(1.55,.9,1.16),r=.84);camera((0,-5.6+.5*e,1.55),(0,2,1.35),32,9,(0,1,1.1))
    else:
        bg,mx=sky('dawn','morn',.80,az=0,glow_=.7);hzall(PALS['dawn'][0][1],1.);H,SE,gr=beach(y0=2.2,near=5.,c=(0,6),amp=.55,deep='#24567a',shal='#7fbdb2',**hzc('dawn',.80));warm(1.6,(0,14,2.6),(1,.58,.32));F_=Lt('AREA',(-2,-8,5),(0,1,.8),190,(.80,.78,1),5.);HL=Star((0,300,4),44,(1,.62,.32),1.);rocks(20,(-9,9,-2,2.6),smat('#a07a5a',.95),(.06,.4),H,avoid=lambda x,y,s:abs(x)<2.4);GS=Sway(70,(-7,7,-1.4,1.),H,lambda x,y:abs(x)<2.2,h=.5);B0=Bird(1.);BI=[B0]+[Bird(.9,B0) for _ in range(4)]
        def frame(t):
            e=t/DUR;mx.default_value=sm(2.,DUR,t);SE.at(t);GS.at(t);HL.at(t,a=.6+.7*sm(4.5,DUR-.6,t));k=sm(2.0,DUR-.8,t);d=k**1.6;NM.at(t,(-1.35,.8,1.10),r=.80);NK.at(t,(1.35*(1-k),.9+120*d,1.18+3.2*k),r=.86*(1+26*d),a=1-.80*sm(.70,1,k));[b.at(t,(-22+3.*i+2.2*t,48+3*i,9+1.2*(i%2)+.4*S5(t+i)),1.6) for i,b in enumerate(BI)];camera((0,-5.6-.5*e,1.55+.25*e),(0,2,1.45+.10*e),32,9,(0,1+4*k,1.2))
elif SH in(409,412,425,427,418):
    if SH==409:
        world(9,230,.42);warm(3.6,(-6,-5,5));H,SE,gr=beach(y0=1.5,near=3.,c=(0,3.5),amp=.38,slope=.10,hgt=.55);B=Boat();SE.boats=[B];BK=bucket(B.g);BK.location=(.18,-1.6,.17);K=sailor();U=Act(SON);wd=plain('#5a3a22',.8,10,.5);cyl((1.75,.35,-.3),(1.72,.33,.98),.075,wd,.068);RL=RopeLine(40,.017,8);[tube('knot',[(1.735+.088*math.cos(a),.34+.088*math.sin(a),.70+.022*k+.004*a) for a in np.linspace(0,6.2832,20)],[.017,.017],ROPE(),None,0,0,na=8,n=50) for k in(0,1.6)];rocks(14,(-7,7,-1.5,2.2),smat('#a07a5a',.95),(.05,.3),H,avoid=lambda x,y,s:abs(x)<2.6);NM=mus((-2.6,-1.6,1.15),.72,40);NK=khi((-3.2,-.9,1.2),.72,40)
        def frame(t):
            e=t/DUR;B.at(t,-.1,3.15,1.35,SE,dz=-.22,k=.6);B.sail(t,.0);SE.at(t);g=ges(t,.45,2.7);K.at(t,(-.35,.30,float(H(-.35,.3))),-.32,yaw=-.15,pit=-.02,op=vo(SH,t,'K',.45,2.9),smile=.8,happy=.5*sm(2.6,3.,t),R=blend('rest','open',g,-1),L=blend('rest','point' if 0 else 'offer',g*.0,1));w=.5+.5*S5(t*4.2)
            U.at(t,(1.22,.42,float(H(1.2,.4))),1.45,yaw=.15,pit=.22,smile=.65,R=np.array([.275,-.10,.83,.115,-.335,.80+.03*w,.2,-1,.1,.6,-.1,-.4]),L=np.array([.275,-.10,.83,.115,-.36+.03*w,.86-.03*w,-.2,-1,.1,-.6,-.1,-.4]),lean=.06);bpy.context.view_layer.update();h1=U.D['mitt'][0].matrix_world.translation;h2=U.D['mitt'][1].matrix_world.translation;bw=B.g.matrix_world@Vector((0,-2.62,1.0));RL.put([(1.70,.30,.72),tuple(h1+Vector((.03,0,-.02))),tuple(h2+Vector((.03,.02,-.01))),(1.15,.55,.50),(.9,1.0,.32)]+sag((.9,1.0,.32),tuple(bw),.06,8)[1:]);NM.at(t);NK.at(t);camera((.35-.35*e,-4.6+.35*e,1.6),(.35,.9,1.02),37,7,(.1,.4,1))
    elif SH==412:
        world(9,230,.42);warm(3.6,(-6,-6,5),f=60);H=shore(y0=-14.5,slope=.12,hgt=.7);H2=lambda x,y:H(x,-np.asarray(y,float)-3.);gr=smat('#c9a873',.95,3,.5,.05,.2);field(H2,-60,60,2,50,220,160,gr);hills(smat('#a47c5e',.95,.4,.6,.4,.25),6,60,130,110,20);[house(x,y,3.,2.3,r_,i,.55) for i,(x,y,r_) in enumerate(((-9,26,.2),(-4.6,28,-.1),(6,27,-.2),(10.4,25,.1)))];[palm((x,y,.6),4.4,i,1.1) for i,(x,y) in enumerate(((-6.8,24),(2,26),(8.2,23.4)))]
        SE=Sea((0,0),3.5,900,(320,320),amp=.50,H=H2);B=Boat(mast=False,hole=1);SE.boats=[B];B.pl.hide_render=True;WT=ply('bilge',[tuple(B.sec(np.array([u]),np.array([0.]))[0]*[0,1,0]+[q*(B.wat(u,.205)-.006),0,.205]) for q,U_ in((1,np.linspace(-.72,.72,24)),(-1,np.linspace(.72,-.72,24))) for u in U_],plain('#4d96a6',.06,3,.15),.004,B.g);K=onboat(sailor(),B);U=onboat(Act(SON),B);BK=[bucket(),bucket()];DW=[ball((0,0,0),1.,plain('#a5d4dc',.05,4,.0),(1,1,1),None,3) for _ in range(2)];DR=[Drops(16),Drops(16)]
        def frame(t):
            e=t/DUR;B.at(t,-.35+.55*e,.0+.25*e,1.85,SE,dz=-.32);SE.at(t)
            for i,(a,b,p,rz,s_) in enumerate(((K,BK[0],(.0,.72,.15),.55-1.85,-1),(U,BK[1],(.0,-.72,.15),-.55-1.85,1))):
                T_=1.9;c=(t+.95*i)/T_;q=c%1;tk=(ges(t,.25,2.1,.4,.4) if i else ges(t,2.7,5.2,.4,.4));d=sm(.0,.24,q)-sm(.30,.55,q);th=sm(.52,.70,q)-sm(.86,1.,q);h=.80-.27*d+.08*th;R,L=hold2(h,-.33-.10*th,.150);side=.85*th*(-1 if i==0 else 1)
                a.at(t,p,rz+side,yaw=-.35*side*0+(.55 if i else -.5)*tk*(1-d),pit=.20*d-.05*tk,lean=.30*d+.04,sq=.05*d,op=vo(SH,t,'U' if i else 'K',.3 if i else 2.7,2.3 if i else 5.1),smile=-.35,R=R,L=L,sway=.5);bpy.context.view_layer.update();h1=a.D['mitt'][0].matrix_world.translation;h2=a.D['mitt'][1].matrix_world.translation;f=a.g.matrix_world.to_3x3()@Vector((0,-1,0));f.normalize();c_=(h1+h2)/2+f*.035;up=Vector((0,0,1));tl=1.15*th-.35*d*0;x_=(h2-h1).normalized();z_=(up*math.cos(tl)+f*math.sin(tl)).normalized();y_=z_.cross(x_).normalized();x_=y_.cross(z_);M=Matrix((x_,y_,z_)).transposed().to_4x4();b.matrix_world=Matrix.Translation(c_-z_*.13)@M@Matrix.Scale(.84,4)
                full=.32<q<.64;lv=c_-z_*.13+z_*.235*.84;DW[i].matrix_world=Matrix.Translation(lv)@M@Matrix.Diagonal((.145,.145,.02,1)) if full else Matrix.Translation((0,0,-90));c0=math.floor(c)*T_-.95*i+.62*T_;splash(DR[i],t,c0,tuple(c_+f*.22+Vector((0,0,.02))),int(c)+i*7,.75,.0)
            camera((-.5+.5*e,-5.6+.4*e,2.0-.1*e),(-.05,.2,1.0),36,8,(0,0,1))
    elif SH==425:
        world(8,230,.42);warm(3.8,(-6,-6,4.6),f=70);H,SE,gr=beach(y0=1.9,near=4.,c=(0,5),amp=.42,slope=.09,hgt=.6);B=Boat(patch=True);hull_patch(B);SE.boats=[B];K=sailor();U=Act(SON);B.g.name='bt';RL=RopeLine(20,.013,8);rocks(16,(-8,8,-2,2.4),smat('#a07a5a',.95),(.05,.3),H,avoid=lambda x,y,s:abs(x)<3.4);B0=Bird(1.);BI=[B0]+[Bird(.9,B0) for _ in range(3)]
        def frame(t):
            e=t/DUR;zb=float(H(.2,1.9));B.at(t,.2,2.1,-1.95,None,dz=zb+.14,roll=-.14);k=sm(.5,3.9,t);B.sail(t,k,.35+.65*k);SE.at(t);pl=S5(t*5.2)*(1-sm(3.7,4.1,t));z0=float(H(-.9,.45));R=np.array([.28,-.10,.95,.10,-.30,1.16+.12*pl,.2,-.4,.8,.7,0,0]);L=np.array([.28,-.10,.93,.10,-.31,1.10-.12*pl,-.2,-.4,.8,-.7,0,0]);h=sm(4.0,4.7,t);K.at(t,(-1.35,.95,z0),1.85-1.45*h,pit=-.20*(1-h),smile=.75,happy=.6*sm(4.4,5.,t),R=R*(1-h)+pose('rest',-1)*h,L=L*(1-h)+pose('chest',1)*h,lean=-.05*(1-h));bpy.context.view_layer.update();yd=B.g.matrix_world@Vector((0,-.36,3.35))
            if t<4.0: a=K.D['mitt'][0].matrix_world.translation;b=K.D['mitt'][1].matrix_world.translation;hi,lo=(a,b) if a.z>b.z else (b,a);RL.put([tuple(yd),tuple(hi),tuple(lo),(lo.x+.05,lo.y-.05,z0+.45),(lo.x+.15,lo.y-.10,z0+.03),(lo.x+.4,lo.y-.2,z0+.02)])
            else: q=B.g.matrix_world@Vector((.80,.4,.92));RL.put([tuple(yd),tuple(q),tuple(q+Vector((0,-.1,-.3)))])
            U.at(t,(1.65,.80,float(H(1.65,.8))),-1.95+1.6*sm(4.1,4.8,t),pit=-.22*(1-h),smile=.75,happy=.6*sm(4.5,5.,t),R=blend('rest','raise',ges(t,4.5,9),-1),L='rest');[b.at(t,(-7+1.5*i+1.0*t,14+i,6.0+.3*(i%2)+.3*S5(t+i)),1.6) for i,b in enumerate(BI)];camera((-1.0+.6*e,-5.7+.2*e,1.70),(.10,1.8,1.62),32,9,(0,1.5,1.2))
    elif SH==427:
        PH=hzc('dusk',1.0);sky('dusk',k=1.0,az=8,glow_=.9);SE=Sea((0,4),5.,900,(330,330),amp=.85,deep='#24507a',shal='#7ab0b4',**PH);warm(1.9,(2,14,2.2),(1,.50,.26));Lt('AREA',(-4,-9,6),(0,2,1),420,(.78,.76,1),6.);SU=ball((42,300,19),12,emat((1,.42,.13),4.),(1,1,1),None,4);SU.visible_shadow=False;HL=Star((42,302,19),75,(1,.45,.18),1.);B=Boat();hull_patch(B);SE.boats=[B];K=onboat(sailor(),B);U=onboat(Act(SON),B);B0=Bird(1.);BI=[B0]+[Bird(.9,B0) for _ in range(4)]
        def frame(t):
            e=t/DUR;B.at(t,-.8+1.4*e,1.2+13*e,2.95,SE);B.sail(t);SE.at(t);HL.at(t);W=ges(t,5.6,8.6);wv=pose('raise',1)+np.array([0,0,0,.09*S5(t*7),0,0]+[0]*6);K.at(t,(-.05,1.05,.15),0.,smile=.7);U.at(t,(.10,-1.15,.15),0+3.14*0,smile=.7,happy=.5*W,L=pose('rest',1)*(1-W)+wv*W);[b.at(t,(-14+2.*i+1.4*t,30+2*i,8.5+.8*(i%2)+.3*S5(t+i)),1.6) for i,b in enumerate(BI)];camera((.2,-8.6-.6*e,2.3+.7*e),(.6,3,1.45+.2*e),33,10,(0,1.5+12*e,1.2))
    else:
        PH=hzc('dusk',1.);sky('dusk',k=1.0,az=10,glow_=.9);hzall(PALS['dusk'][0][1],1.1);H,SE,gr=beach(y0=1.2,near=6.,c=(0,8),amp=.55,deep='#1f4664',shal='#6fa9a8',**PH);warm(1.7,(-5,10,3.),(1,.52,.30));Lt('AREA',(-3,-8,5),(0,2,1),300,(.76,.76,1),5.);KS=Boat(L=2.6,W=.80,D=.95,cols=('#3a2a2c','#322428','#433033','#2c2024'),sail='#3b2a44',stripe='#7a2f26');KS.g.scale=(4.2,)*3;BN=[Banner((0,2.5,1.2),'#7a2f26',1.0,.55,KS.g,1.),Banner((0,-.27,3.5),'#7a2f26',.75,.50,KS.g,0.)];B1,B2=Boat(),Boat(cols=('#94643a','#7a5230','#a5703f','#86592f'),stripe='#b5583f');SE.boats=[KS,B1,B2];ho=empty((0,0,0),KS.g);ho.scale=(1/4.2,)*3;SO=[]
        for i,(x,y) in enumerate(((.0,-1.75),(-.42,-1.1),(.42,-1.1),(-.5,.9),(.5,.9))): a=soldier(i);a.g.parent=ho;SO.append((a,(x*4.2,y*4.2,.62*4.2)))
        wd=plain('#5a3a22',.8,10,.5);[cyl((x,.6,-.3),(x,.6,.85),.07,wd,.06) for x in(-1.7,2.0)];RL=[RopeLine(24,.016,8) for _ in range(2)]
        def frame(t):
            e=t/DUR;KS.at(t,-5.2+4.4*e,52-10*e,.62,SE,dz=-1.15,k=.35);KS.sail(t);[b.at(t) for b in BN];B1.at(t,-2.1,2.75,.25,SE,dz=-.22,k=.7);B2.at(t,2.4,3.0,-.35,SE,dz=-.22,k=.7);B1.sail(t,0);B2.sail(t,0);SE.at(t);[a.at(t,p,0,R='rest',L='rest') for a,p in SO]
            for r_,b,x in((RL[0],B1,-1.7),(RL[1],B2,2.0)): p=b.g.matrix_world@Vector((0,-2.62,.95));r_.put([(x,.6,.72)]+sag((x,.6,.70),tuple(p),.08,8)[1:])
            camera((-.4+.6*e,-6.3+.5*e,2.1),(-.1,6,2.35),33,11,(0,10,1.5))
elif SH in(410,430,424):
    world(9,230,.44) if SH!=424 else world(10,230,.42);warm(3.7,(-6,-5,5))
    if SH==410:
        SE=Sea((.2,.2),1.8,900,(330,330),amp=.42);B=Boat(mast=False);SE.boats=[B];SP=Sparrow(.27);DR=Drops(20);NM=mus((0,0,-9));NK=khi((0,0,-9));Q0=Vector((-3.2,-1.6,2.4));W0=Vector((.95,-1.75,.03));SE.dents=[ripple((W0.x,W0.y-.05),3.62,.030,.6)]
        def frame(t):
            e=t/DUR;B.at(t,-.6,.6,1.15,SE,dz=-.24,k=.8);z=B.g.matrix_world;E_=z@Vector((-.74,-.95,.985)) if 0 else z@Vector(tuple(B.sec(np.array([-.42]),np.array([1.]))[0]*np.array([-1,1,1])))+Vector((0,0,.125));E_=Vector(E_);SE.at(t);w=W0.copy();w.z=float(SE.h(W0.x,W0.y,t))+.155
            if t<1.7: u=t/1.7;v=sm(0,1,u);p=Q0.lerp(E_,v)+Vector((0,0,.35*S5(v*3.1416)));fl=1-sm(1.5,1.72,t);dr=False;rz=math.atan2(E_.x-Q0.x,-(E_.y-Q0.y));pt=-.35*fl;bd=0
            elif t<2.75: p=E_;fl=0;dr=False;rz=1.35;pt=0;bd=.12*max(0,S5((t-1.7)*6));
            elif t<3.55: v=sm(2.75,3.55,t);p=E_.lerp(w,v)+Vector((0,0,.45*S5(v*3.1416)));fl=sm(2.75,2.85,t);dr=False;rz=1.35+.0*v;pt=.25*v;bd=.55*v
            elif t<3.95: p=w;fl=1;dr=t>3.7;rz=1.35;pt=.25;bd=.55+.12*S5((t-3.55)*8)
            elif t<4.95: v=sm(3.95,4.95,t);p=w.lerp(E_,v)+Vector((0,0,.40*S5(v*3.1416)));fl=1-sm(4.8,4.97,t);dr=True;rz=1.35+3.1*(sm(0,.35,v)-sm(.75,1,v));pt=-.15*fl;bd=.55*(1-sm(3.95,4.3,t))
            else: p=E_;fl=0;dr=True;rz=1.35-.35*sm(5.,5.4,t);pt=0;bd=0
            SP.at(t,p,rz,yaw=(.5*(1 if int(t*2.2)%2 else -.4)*(1-fl) if t<5 else .2),bend=bd,fly=fl,pitch=pt,drop=dr);splash(DR,t,3.62,tuple(w+Vector((.0,0,-.14))),4,.42);k=sm(2.5,3.7,t)*(1-sm(4.1,5.0,t));camera((1.30-.2*e,-3.75+.15*e,.98-.10*k),(.02+.62*k,-.55-.45*k,.92-.58*k),46,5,(E_.x*(1-k)+w.x*k,E_.y*(1-k)+w.y*k,.7))
    elif SH==430:
        SE=Sea((0,8),7.,900,(300,300),amp=.55,z=-.75);v=np.linspace(-1,1,30);tube('gun',[(q*3.,.0+.30*q*q*.3,-.055+.03*q*q) for q in v],[.055,.055],plain('#5a3a22',.72,10,.55),None,0,0,na=20,n=120);[boxm((0,.03+.0*i,-.17-.15*i),(6.4,.05,.145),plain(c,.7,9,.55),.012) for i,c in enumerate(('#2f7f86','#8a5a34','#966540','#7a4d2b','#8a5a34'))];SP=Sparrow(.34);D1=ball((0,0,-90),.0068,plain('#bfe4ee',.03,4,.0),(1,1,1.3));TF=6.6
        def frame(t):
            e=t/DUR;SE.at(t);yw=key(t,[(0,.35),(1.2,.35),(1.35,-.25),(2.6,-.25),(2.8,.10),(4.4,.10),(4.55,.45),(5.6,.45),(5.8,.0)]);SP.at(t,(.0,0,.115),.72,yaw=float(yw),pit=-.05+.10*sm(5.9,6.3,t),bend=.10*sm(5.9,6.4,t),open_=0,drop=t<TF);bpy.context.view_layer.update();p=SP.drop.matrix_world.translation;d=max(0,t-TF);D1.location=(p.x,p.y,p.z-.2*d-3.2*d*d) if t>=TF else (0,0,-90);k=sm(0,DUR,t);camera((.62-.42*k,-1.22-.10*k,.40+.02*k),(.05+.06*k,0,.185),50-4*k,2.6+1.2*k,tuple(SP.h.matrix_world.translation))
    else:
        H,SE,gr=beach(y0=.6,near=2.2,c=(.4,3.),amp=.55,slope=.12,hgt=.45);rk=smat('#a07a5a',.95,1.6,.6,.08,.25);cr=crag((-.45,.55,.05),(1.0,.75,.72),3,rk,.62);crag((-2.4,1.5,.0),(1.2,.9,.6),5,rk,.6);crag((2.8,2.2,-.1),(.8,.7,.5),6,rk,.6);rocks(10,(-4,4,-1.,.9),rk,(.05,.2),H,avoid=lambda x,y,s:abs(x+.4)<1.3);SP=Sparrow(.34);bpy.context.view_layer.update();h_=cr.ray_cast(Vector((.15,-.15,5)),Vector((0,0,-1)));zr=h_[1].z+cr.location.z;TF=4.0
        def frame(t):
            e=t/DUR;SE.at(t);yw=float(key(t,[(0,.2),(.9,.2),(1.05,-.55),(2.0,-.55),(2.15,.35),(3.1,.35),(3.3,0)]));u=max(0,t-TF);p0=Vector((-.30,.40,zr+.116));fl=sm(TF-.02,TF+.12,t);p=p0+Vector((1.1*u,2.6*u,.55*u+.20*S5(min(u,1)*3.14)));SP.at(t,p,1.9+.75*sm(3.3,3.7,t),yaw=yw,bend=.35*(sm(3.55,3.85,t)-sm(4.,4.12,t)),fly=fl,pitch=-.30*fl);camera((.55-.35*e,-1.55+.05*e,zr+.50),(.10,1.0,zr+.12),38,5,tuple(p0))
elif SH==411:
    world(9,230,.36);warm(2.6,(-6,-3,6));SE=Sea((0,0),3.,900,(300,300),amp=.30);B=Boat(mast=False,hole=1);SE.boats=[B];NK=khi((.9,.35,1.25),.62,60);WT=[];BK=bucket(B.g);BK.location=(-.12,1.45,.16);cp=B.pc.copy();DR=Drops(14,.012)
    wm=plain('#5fa9b4',.05,3,.12);us=np.linspace(-.80,.80,40);W_=poly('bilge',np.zeros((40*9,3)),[(i*9+j,(i+1)*9+j,(i+1)*9+j+1,i*9+j+1) for i in range(39) for j in range(8)],wm,par=B.g);sp_=lathe('spr',[(0,.13,1),(.03,.085,1),(.075,.045,1),(.10,.006,1)],wm,na=40,nz=24,yr=1,par=B.g)
    def frame(t):
        e=t/DUR;B.at(t,0,0,0.,SE,dz=-.24,k=.6);SE.at(t);k=sm(1.0,2.5,t);k2=sm(2.4,3.6,t);B.pl.location=cp+Vector((-.10*k+-.42*k2,-.02*k+.10*k2,.34*k-.13*k2));B.pl.rotation_euler=(.10*k,-.55*k+.35*k2,.55*k2+.05*S5(t*2)*k);f=sm(1.5,DUR+1.5,t);zl=.035+.165*f;R_=sm(1.4,5.2,t)
        P=[]
        for u in us:
            r_=.95*R_;w=B.wat(u,zl)-.004 if B.keel(u)<zl-.002 else 0.;q=np.linspace(-1,1,9)
            x=q*w;y=np.full(9,u*B.L);d=np.hypot(x-cp.x,y-cp.y);z=zl+.006*np.sin(x*9+t*3)+.005*np.sin(y*7-t*2.6)+.018*np.exp(-(d/.16)**2)*np.sin(t*9)*k-(.12*np.clip((d-1.9*R_)/.15,0,1));P.append(np.stack([x,y,z],1))
        fs(W_,np.concatenate(P));W_.data.shade_smooth();W_.hide_render=t<1.4;sp_.location=(cp.x,cp.y,zl-.03);sp_.scale=(1+.08*S5(t*11),1+.08*S5(t*9+1),max(.02,k*(1+.25*S5(t*8.3))));sp_.hide_render=k<.05
        NK.at(t,B.g.matrix_world@Vector((.72,.55,1.22)),a=.75+.35*(sm(.6,1.4,t)-sm(3.2,4.4,t)),r=.62);camera((-.95+.25*e,-2.15+.30*e,2.25-.25*e),(cp.x*.75,.02,.12),36,5,tuple(cp+Vector((0,0,-.1))))
elif SH==413:
    H=lambda x,y:.05*noise2(np.asarray(x,float),np.asarray(y,float),1.7,4);bg,_=world(9,230,.40);gr=smat('#a9a070',.95,3,.5,.05,.22);field(H,-60,60,-16,70,280,230,gr);pa=smat('#d0aa7c',.95,2.2,.4,.04,.16);yy=np.linspace(-5,60,130);poly('path',np.concatenate([np.stack([.9*np.sin(yy*.22)+q*(.72+.10*np.sin(yy*1.3+q)),yy,[float(H(.9*math.sin(a*.22)+q*.72,a))+.045-.075*abs(q) for a in yy]],1) for q in(-1,0,1)]),[(i+130*j,i+130*(j+1),i+1+130*(j+1),i+1+130*j) for i in range(129) for j in(0,1)],pa);hills(smat('#a47c5e',.95,.4,.6,.4,.25),6,46,120,110,22);SU=Lt('SUN',(-7,-3,4.4),(0,0,0),3.7,(1,.72,.46),.05);[house(x,y,3.1,2.4,r_,i) for i,(x,y,r_) in enumerate(((-6.4,14,.35),(6.6,15.5,-.3),(-9.6,20,.2),(3.4,23,-.1),(10,22,-.4)))];T=tree(smat('#5f8a3c',.7,4,.2,.02,.3),smat('#6b4a30'),4);T.location=(3.6,6.4,0);clone(T,(-4.6,8.6,0),2,.9);GS=Sway(230,(-7,7,-1.8,9),H,lambda x,y:abs(x-.9*math.sin(y*.22))<1.25,h=.42);toycart((-.18,.1,float(H(-.18,.1))+.040),.65).scale=(1.5,)*3;rocks(30,(-7,7,-2,9),smat('#b8a486',.95),(.04,.15),H,avoid=lambda x,y,s:abs(x-.9*math.sin(y*.22))<.9,seed=4);LV=[]
    def frame(t):
        e=t/DUR;k=sm(2.6,5.6,t);SU.data.energy=3.7*(1-.86*k);SU.data.angle=.05+.5*k;bg.inputs[1].default_value=.40-.14*k;[q.inputs[1].__setattr__('default_value',.72-.24*k) for q in HZ];GS.at(t,.9+.7*k);camera((.75-.55*e,-3.3+.75*e,1.15-.18*e),(-.05,1.0+.2*e,.42),36,4.2,(-.15,.1,.2))
elif SH==415:
    sky('dusk',k=1.2,az=-40);hzall(PALS['dusk'][0][1],1.);wl=[smat(c,.95,1.4,.4,.04,.16) for c in('#d9bd93','#c7a67a','#dcb98a')];gr=smat('#b8946a',.95,2.2,.5,.05,.2);field(lambda x,y:.025*noise2(x,y,1.2,4),-30,30,-9,30,160,140,gr);warm(1.9,(-5,-6,4.2),(1,.62,.38));Lt('AREA',(2,-6,4),(0,3,1),190,(.82,.80,1),4.);DO=[];wd=plain('#5a3a22',.8,10,.5)
    for i,(x,h,yy) in enumerate(((-3.25,3.0,3.9),(0,3.6,3.7),(3.25,2.8,3.9))):
        wallhole(yy,x-1.62,x+1.62,h,(x-.58,x+.58,0,2.15),wl[i],.34);boxm((x,yy,h+.07),(3.36,.5,.16),wl[(i+1)%3],.03);boxm((x,yy-.20,2.22),(1.5,.12,.16),wd,.02);boxm((x+1.05,yy-.19,1.75),(.42,.06,.50),plain('#3a2418',.9),.01);[boxm((x+1.05+q,yy-.23,1.75),(.03,.03,.5),wd,.004) for q in(-.1,0,.1)];boxm((x,yy+2.4,1.5),(3.2,.1,3.),plain('#a87a4a',.95),.01);boxm((x,yy+1.3,-.0),(3.2,2.4,.04),plain('#8a6a48',.95),.005);boxm((x,yy+1.3,2.9),(3.2,2.5,.05),wd,.01);Lt('POINT',(x-.3,yy+1.1,1.9),(0,0,0),26,(1,.62,.30),.2);[cyl((x-1.3+.65*k,yy-.35,h-.25),(x-1.3+.65*k,yy+.1,h-.25),.05,wd) for k in range(5)];DO.append(pdoor((x-.58,yy+.10,0),1.16,2.13))
    P_=[Act(TOWN[i]) for i in(0,3,2)];X_=[(-3.12,4.38),(.12,4.18),(3.35,4.38)];NM=mus((-1.05,-.2,1.0),.50,34);NK=khi((-.05,-.45,1.05),.52,34);pt=lathe('pt',[(0,.16,1),(.1,.26,1),(.35,.32,1),(.55,.20,1),(.62,.14,1),(.68,.18,1)],plain('#a8552f',.7,14,.35),na=64,nz=50,yr=1,thick=.015);pt.location=(1.35,3.3,0)
    def frame(t):
        e=t/DUR;NM.at(t,(-1.85+.25*e,.9,1.0));NK.at(t,(-1.05+.25*e,.75,1.05))
        for i,(a,(x,y),d) in enumerate(zip(P_,X_,DO)): T0=.35+1.35*i;s_=sm(T0,T0+.25,t)*(1-sm(T0+.95,T0+1.2,t));k=sm(T0+.8,T0+1.45,t);c=sm(T0+1.15,T0+2.0,t);a.at(t,(x,y+.55*k,.02),(-.25,.0,.25)[i]*-1*(1-k)+2.6*k*(1 if i!=2 else -1),yaw=.42*S5((t-T0)*7.5)*s_,pit=.04,smile=-.45,R=blend('rest','fwd',.7*s_,-1),L='rest');d.rotation_euler=(0,0,1.62*(1-c))
        camera((-.3+.6*e,-5.7+.35*e,1.65),(.05,3.6,1.35),33,8,(0,3.6,1.2))
elif SH in(416,421,433,426):
    if SH==416: sky('dusk',k=1.2,az=30);hzall(PALS['dusk'][0][1],1.);amb=0
    H=lambda x,y:.045*noise2(np.asarray(x,float),np.asarray(y,float),1.7,4)*np.clip(np.abs(np.asarray(y,float)-2.)*1.2,.1,1);gr=smat('#b3a273' if SH!=416 else '#b8946a',.95,3,.5,.05,.2);field(H,-60,60,-16,70,260,220,gr);hills(smat('#a47c5e',.95,.4,.6,.4,.25),6,46,120,110,22);[house(x,y,3.1,2.4,r_,i) for i,(x,y,r_) in enumerate(((-7.2,11,.3),(-3.1,13.5,.05),(4.2,13,-.1),(8.2,11,-.35)))];WA=Wall(-2.1,2.1,2.15,2.1);WS=[Wall(-6.6,-2.1,1.35,2.1,0,5),Wall(2.1,6.6,1.45,2.1,0,7)];[w.at(0,1) for w in WS]
    rocks(26,(-7,7,-1.5,1.7),smat('#b8a486',.95),(.04,.16),H,avoid=lambda x,y,s:abs(x)<2.2 and y<1.4,seed=4);lf=smat('#5f8a3c',.7,4,.2,.02,.3);tr=smat('#6b4a30')
    if SH==416:
        warm(1.5,(-6,-5,4.),(1,.58,.34));Lt('AREA',(3,-7,4),(0,2,1),200,(.80,.80,1),4.);NM=mus((0,0,-9),.74,40);NK=khi((0,0,-9),.9,150);D=Dust(14,'#c9b49a');T=tree(lf,tr,4);T.location=(5.2,4.6,0);GS=Sway(90,(-6.5,6.5,-.8,1.9),H,lambda x,y:abs(x)<2.4,h=.4)
        def frame(t):
            e=t/DUR;k=sm(2.6,7.0,t);WA.at(t,k);GS.at(t);NK.at(t,(1.55-3.0*sm(2.4,7.0,t),.62,1.15+.35*S5(sm(2.4,7.,t)*3.14)),r=.88+.12*S5(k*3.14),a=.85+.45*S5(k*3.1416));NM.at(t,(-3.0,-.15,1.05),r=.70)
            for i in range(14): q=(t*.55+i*.37)%1;D.put(i,(-2+4.*((i*.618)%1),1.75,.15+.5*q),.35+.5*q,.30*S5(k*3.1416)*S5(q*3.1416))
            camera((1.2-1.1*e,-5.3+.4*e,1.55),(-.15,2.0,1.12),34,8,(0,1.9,1.1))
    else:
        old=SH!=421;world(10,230,.42);warm(3.6,(-6,-5,5),f=50);WA.at(0,1);T=tree(lf,tr,4);T.location=(3.55,3.5,0);T.scale=((.62,)*3 if not old else (1.30,)*3);GS=Sway(110 if not old else 170,(-6.5,6.5,-.9,1.9),H,lambda x,y:abs(x)<2.2 and y<1.75,h=.34 if not old else .45);flowers(26,(-5,5,.9,1.8),('#f3d06a','#e58fa6'),H,lambda x,y,s:abs(x)<1.3,h=(.12,.28))
        g_=lambda o,s,**k:dict(o,s=s,**k)
        if SH==421:
            C1,C2=Act(BOYA),Act(BOYB);BL=ball((0,0,.11),.11,plain('#c4577a',.6,20,.2),(1,1,1),None,3);BL2=tube('bn',[(.112*math.cos(a),.112*math.sin(a),0) for a in np.linspace(0,6.2832,24)],[.012,.012],plain('#f3d06a',.6),BL,0,0,na=8,n=60);T1=[.35,1.75,3.15,4.55]
            def frame(t):
                e=t/DUR;i=int(max(0,(t-.35)//1.4));u=((t-.35)%1.4)/1.4 if t>.35 else 0;a,b=(-1.0,.95) if i%2==0 else (.95,-1.0);x=a+(b-a)*sm(0,.80,u) if t>.35 else -1.0;BL.location=(x,.62,.115+.10*abs(S5(u*9.4))*(1-u));BL.rotation_euler=(0,x/.11,.5)
                for A_,sx,own in((C1,-1.42,0),(C2,1.38,1)): kk=max([math.exp(-((t-q)/.16)**2) for j,q in enumerate(T1) if j%2==own]);h,sq=hop(t,(1.45,2.85)[own] if own==0 else 1.5+1.4*own*.0,2,.42,.07);A_.at(t,(sx,.72,h),(1.12 if own==0 else -1.12),yaw=(-.25,.25)[own],pit=.12-.1*kk,smile=.85,happy=.75*(.5+.5*S5(t*1.7+own)),op=.35*max(0,S5(t*3+own*2)),lean=.12*kk,sq=sq,R=blend('open','raise',.5+.5*S5(t*2.6+own),-1),L=blend('open','raise',.5+.5*S5(t*2.3+1+own),1))
                camera((-.7+.8*e,-4.4+.3*e,1.35),(.0,1.4,.85),36,7,(0,.7,.6))
        else:
            C1,C2=Act(g_(BOYA,1.05)),Act(g_(BOYB,.98))
            def frame(t):
                e=t/DUR
                if SH==433:
                    k=ges(t,.7,3.6);C1.at(t,(-.48,1.0,0),.42-1.0*0,yaw=.18-.5*sm(.3,1.,t)*0,pit=-.02,smile=.65,happy=.4*sm(2.6,3.2,t),R=blend('rest','open',k,-1),L='rest');C2.at(t,(.52,1.02,0),-.42,yaw=-.12,pit=.04+.10*max(0,S5((t-1.4)*4))*(1.2<t<3),smile=.65,happy=.4*sm(2.8,3.4,t),L=blend('rest','chest',sm(1.2,1.9,t),1));camera((-.5+.7*e,-4.7+.5*e,1.5),(.1,1.6,1.12),36,7,(0,1.0,1.1))
                else:
                    a=np.array([.33,.06,.93,.47,.03,1.0,.3,-.55,-.7,0,-.5,-.7]);C1.at(t,(-.36,.95,0),.10,yaw=.16,smile=.7,happy=.5*sm(2.2,2.8,t),roll=-.03,L=pose('rest',1)*(1-sm(.3,1.1,t))+a*sm(.3,1.1,t),R='rest');C2.at(t,(.36,.93,0),-.10,yaw=-.16,smile=.7,happy=.5*sm(2.4,3.0,t),roll=.04,L='rest',R=blend('rest','chest',sm(.9,1.6,t),-1));camera((.45-.5*e,-4.2+.4*e,1.45),(.0,1.5,1.12),38,7,(0,.95,1.1))
elif SH in(431,419,423):
    world(9,230,.42);warm(3.6,(-6,-6,5),f=60);H,SE,gr=beach(y0=2.6 if SH!=423 else 2.2,near=4.,c=(0,5.5),amp=.45,slope=.09,hgt=.6);rocks(18,(-9,9,-2,2.8),smat('#a07a5a',.95),(.05,.3),H,avoid=lambda x,y,s:abs(x)<3.6);B=Boat(hole=SH!=423);B.g.name='bt'
    if SH!=423: B.pl.hide_render=True
    else: hull_patch(B)
    if SH==431:
        KS=Boat(L=2.6,W=.80,D=.95,cols=('#3a2a2c','#322428','#433033','#2c2024'),sail='#3b2a44',stripe='#7a2f26');KS.g.scale=(4.2,)*3;SE.boats=[KS];S1,S2=soldier(0),soldier(1);P2=Path(lambda t:(1.30+.95*max(0,t-2.75-.0)-.0,.55-.10*max(0,t-2.75)),DUR+2,stride=1.0);P1=Path(lambda t:(-1.05+.95*max(0,t-3.0),.50-.10*max(0,t-3.0)),DUR+2,stride=1.0)
        def frame(t):
            e=t/DUR;B.at(t,.1,2.0,-1.62,None,dz=float(H(.1,2.0))+.22,roll=-.46);B.sail(t,0);KS.at(t,8,46,.9,SE,dz=-1.15,k=.3);KS.sail(t);SE.at(t);l=sm(.2,.9,t)*(1-sm(1.5,2.0,t));w=ges(t,1.75,2.7,.35,.35);(x,y),h,wk=P1(t);r0=.80;tr=sm(2.7,3.15,t);S1.at(t,(x,y,float(H(x,y))),r0*(1-tr)+1.67*tr,walk=wk if wk[2]>.03 else None,pit=.22*l,lean=.16*l,yaw=.62*l*(1-w)+.1*w,smile=-.4,L=blend('rest','raise',w,1)+np.array([0,0,0,.10*S5(t*10)*w,0,0]+[0]*6) if wk[2]<.03 else None);(x,y),h,wk=P2(t);tr=sm(2.4,2.9,t);S2.at(t,(x,y,float(H(x,y))),-1.45*(1-tr)-4.61*tr,walk=wk if wk[2]>.03 else None,pit=.20*l,lean=.12*l,yaw=.55*S5((t-1.6)*8)*(sm(1.5,1.7,t)-sm(2.2,2.4,t)),smile=-.4);camera((-1.6+.7*e,-4.6+.3*e,1.75),(.2,1.4,.95),35,7,(.1,1.2,.8))
    elif SH==419:
        K,U=sailor(),Act(SON);S1,S2=soldier(0),soldier(1);PS=[rpath((1.55,1.15),(.72,-.06),.95),rpath((2.45,.85),(.72,-.06),.95)]
        def frame(t):
            e=t/DUR;B.at(t,-.2,2.3,-1.70,None,dz=float(H(-.2,2.3))+.18,roll=-.36);B.sail(t,0);SE.at(t);[a.at(t,(P(t)[0][0],P(t)[0][1],float(H(*P(t)[0]))),P(t)[1],walk=P(t)[2]) for a,P in zip((S1,S2),PS)];h=sm(5.7,6.5,t);j,sq=hop(t,.55,2,.44,.05);g=ges(t,.4,2.4);zu=float(H(.5,.3))
            U.at(t,(.62-.24*h,.30,zu+j),-1.05+.92*h,yaw=-.30+.15*h,smile=.8,happy=.7*h,op=vo(SH,t,'U',.3,2.7),sq=sq,R=blend('rest','open',g,-1)*(1-h)+pose('rest',-1)*h,L=blend('rest','raise',g,1)*(1-h)+pose('chest',1)*h,roll=.05*h);a=np.array([.33,.06,.92,.47,.03,.97,.3,-.55,-.7,0,-.5,-.7]);g2=ges(t,3.1,5.2);K.at(t,(-.62+.26*h,.34,zu),1.0-.86*h,yaw=.25-.10*h,smile=.6+.2*h,happy=.7*h,op=vo(SH,t,'K',3.05,5.8),R=blend('rest','chest',sm(1.0,1.8,t),-1),L=blend('rest','open',g2,1)*(1-h)+a*h,roll=-.04*h);camera((.35-.35*e,-4.1+.45*sm(4.8,6.6,t),1.5),(.10,.9,1.10),38,6,(0,.35,1.1))
    else:
        K,U=sailor(sit=True),Act(SON,sit=True);boxm((-.05,.50,.22),(2.5,.50,.30),plain('#8a6a48',.9,8,.5),.12);SE.boats=[]
        def frame(t): e=t/DUR;B.at(t,1.9,2.3,-1.2,None,dz=float(H(1.9,2.3))+.12,roll=-.24);B.sail(t,0);SE.at(t);k=ges(t,.6,2.9);U.at(t,(.55,.40,.28),-.34,yaw=-.10,pit=-.04,smile=.6,roll=-.13*sm(.5,1.1,t),R=blend('knee','chest',k,-1),L='knee');K.at(t,(-.55,.40,.28),.34,yaw=.10,pit=.05,smile=.65,L=blend('knee','open',k,1),R='knee');camera((.0,-3.9+.4*e,1.45),(.05,.9,1.02),37,6,(0,.4,1))
elif SH in(420,432):
    bg,mx=sky('night','dawn',1.1,az=25)
    if SH==420:
        H=dunes(5,.8,9.,(0,4));gr=smat('#b3a273',.95,3,.5,.05,.2);field(H,-60,60,-16,70,260,220,gr);hills(smat('#a47c5e',.95,.4,.6,.4,.25),6,46,120,110,22);hs=lithouse((.4,6,0),1.15,90);house(-6.6,12,3.,2.3,.3,0);house(7.2,13,3.1,2.4,-.3,2);T=tree(smat('#5f8a3c',.7,4,.2,.02,.3),smat('#6b4a30'),4);T.location=(-3.3,6.2,0);GS=Sway(120,(-6,6,-.5,4.2),H,lambda x,y:abs(x)<1.,h=.4);ML=Lt('SUN',(-5,-6,9),(0,0,0),.9,(.55,.66,1),.03);DL=Lt('SUN',(6,12,3.2),(0,0,0),0,(1,.56,.32),.05);SA=Lt('AREA',(-3,-7,4),(0,3,1),120,(.72,.74,1),4.)
        def frame(t): e=t/DUR;k=sm(1.2,DUR+.6,t);mx.default_value=k;c=np.array((.10,.09,.24))*(1-k)+np.array(PALS['dawn'][0][1])*k;hzall(tuple(c),.45+.5*k);DL.data.energy=1.5*k;SA.data.energy=120+120*k;GS.at(t,.7);camera((-2.2+1.0*e,-5.2+1.5*e,1.7),(.5,6,1.65),34,9,(.4,5,1.2))
    else:
        room(win=(-.95,.95,1.05,2.40));cu=[Curtain(-1.40,-.50,4.50,.45,2.55,'#c98a5a'),Curtain(1.40,.50,4.50,.45,2.55,'#c98a5a',1.4)];carpet(0,2.6,3.0,2.0);CR,CB=cradle((-.15,2.75,.03),.95);bd=plain('#6b4527',.75,10,.5);boxm((1.75,3.6,.33),(.6,.6,.66),bd,.03);LP=lamp((1.75,3.6,.66),26);field(lambda x,y:0*x-.4,-30,30,6,60,8,8,smat('#b7a86a',.95,1.6,.5,.06,.2));T=tree(smat('#5f8a3c',.7,4,.2,.02,.3),smat('#6b4a30'),4);T.location=(1.6,11,-.4);SU=Lt('SUN',(-2.2,12,5.0),(.1,2.6,.5),0,(1,.72,.44),.03);A_=Lt('AREA',(.8,-1.6,2.5),(0,3,.6),14,(.80,.78,1),1.8);WL_=Lt('AREA',(0,4.4,1.8),(0,2,.4),14,(.62,.68,1),1.4);RY=shaft((-1.0,5.1,2.5),(.35,2.2,.3),.42,.75,.26)
        def frame(t): e=t/DUR;k=sm(1.0,6.4,t);mx.default_value=k;bg.inputs[1].default_value=.8+.5*k;c=np.array((.10,.09,.24))*(1-k)+np.array(PALS['dawn'][0][1])*k;hzall(tuple(c),.45+.5*k);[q.at(t,.55) for q in cu];LP(t,1-.45*k);CB.rotation_euler=(0,.075*S5(t*1.5)*math.exp(-t*.12),0);SU.data.energy=4.6*k;A_.data.energy=14+48*k;WL_.data.energy=14+38*k;WL_.data.color=(.62+.38*k,.68+.12*k,1-.42*k);RY.color=(1,1,1,k);RY.hide_render=k<.03;camera((.75-.6*e,-1.2+.75*e,1.62-.08*e),(-.02,2.9,.82),32,6,(-.15,2.7,.5))
elif SH==499:
    # cover picture
    PH=hzc('dusk',.9);sky('dusk',k=.85,az=30,glow_=1.0);SE=Sea((1.2,0),3.5,900,(330,330),amp=.62,deep='#1c4a70',shal='#5fa6ae',**PH);warm(2.4,(-5,-6,4),(1,.66,.40));Lt('AREA',(4,-6,4),(1.4,0,1),240,(.80,.80,1),4.);SU=ball((70,300,26),13,emat((1,.42,.13),4.),(1,1,1),None,4);SU.visible_shadow=False;HL=Star((70,302,26),80,(1,.45,.18),1.1);B=Boat(hole=True,mast=False);SE.boats=[B];K=onboat(sailor(),B);U=onboat(Act(SON),B);B.pl.hide_render=True;NK=khi((1.1,-1.35,.62),.55,70);PLK=ply('plk',[(-.32,-.11,0),(.32,-.11,0),(.32,.11,0),(-.32,.11,0)],B.ms[2],.035);PLK.location=(-.55,-1.95,.10);PLK.rotation_euler=(.12,.10,.35);MB=bpy.data.metaballs.new('wat');MB.resolution=MB.render_resolution=.012;MB.threshold=.35;MO=bpy.data.objects.new('wat',MB);bpy.context.scene.collection.objects.link(MO);WM=bpy.data.materials.new('watm');WM.use_nodes=True;WP=[n for n in WM.node_tree.nodes if n.type=='BSDF_PRINCIPLED'][0];WP.inputs['Base Color'].default_value=(.82,.95,1,1);WP.inputs['Transmission Weight'].default_value=.85;WP.inputs['IOR'].default_value=1.33;WP.inputs['Roughness'].default_value=.04;WP.inputs['Emission Color'].default_value=(.75,.93,1,1);WP.inputs['Emission Strength'].default_value=.16;MB.materials.append(WM)
    def frame(t):
        B.at(t,1.80,.3,1.45,SE,dz=.02,roll=-.30,k=.3);SE.at(t);HL.at(t);bpy.context.view_layer.update();c=B.g.matrix_world@Vector(B.pc)
        K.at(t,(-.05,.80,.24),-1.45+.30,pit=-.10,yaw=.30,roll=-.05,bl=1.,big=1.22,smile=-.55,op=.5,mw=.35,lean=.05,R=blend('chest','raise',.3,-1),L=np.array([.33,-.06,1.02,.33,-.13,1.24,-.6,-.1,.8,-.8,-.4,0]));U.at(t,(-.05,-.80,.24),-1.45-.30,pit=-.10,yaw=-.30,roll=.06,bl=1.,big=1.25,smile=-.55,op=.75,mw=.35,lean=.05,R=np.array([.33,-.06,1.02,.33,-.13,1.24,.6,-.1,.8,.8,-.4,0]),L=blend('chest','open',.4,1));NK.at(t,(c.x,c.y-.10,c.z),r=.50);r=random.Random(5)
        MB.elements.clear()
        def mb(p,q): e=MB.elements.new();e.co=p;e.radius=q
        for w0 in range(5):
            b=w0*1.257+.4;v=.10+.10*r.random();hh=r.uniform(.72,1.12)
            for q in range(46):
                u=q/45*(.80+.15*r.random());z=c.z+.06+hh*4*u*(1-u)
                if u>.55 and r.random()<.55: continue
                mb((c.x+math.cos(b)*v*(.15+2.1*u)+r.uniform(-.01,.01),c.y-.10+math.sin(b)*v*(.15+1.2*u),z),(.075-.045*u)*r.uniform(.75,1.15))
        for q in range(34): u=r.uniform(.3,.95);a=r.uniform(0,6.283);mb((c.x+math.cos(a)*.42*u,c.y-.10+math.sin(a)*.2,c.z+.1+r.uniform(.8,1.25)*4*u*(1-u)),r.uniform(.016,.034))
        camera((.42,-5.7,1.85),(.42,.2,1.36),36,10,(1.7,-.2,1.))
