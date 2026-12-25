# anim.py <shot> <part> <parts> <fps> [single frame time]
import sys,os
A=sys.argv[1:];SH,part,parts,fps=A[0],int(A[1]),int(A[2]),float(A[3]);one=[float(x) for x in A[4:]]
sys.argv=['scene.py','N','trio','14','960'];src=open('scene.py').read();src=src[:src.rindex("t0=time.time();bpy.ops.render.render")];exec(src)
from doll import DOLLS,arm,eyes
DUR={'s4':8.5,'s5':6.5}[SH]
sm=lambda a,b,t:(lambda x:x*x*x*(x*(6*x-15)+10))(min(1,max(0,(t-a)/(b-a))))
def key(t,ks):
    v=np.array(ks[0][1],float)
    for (ta,va),(tb,vb) in zip(ks,ks[1:]):
        if t>=ta: v=np.array(va,float)+(np.array(vb,float)-np.array(va,float))*sm(ta,tb,t)
    return v
def pose(n,q): return {'rest':[.235,.01,.80,.215,-.10,.60, 0,-.4,-1, -q,-.25,0],'raise':[.30,-.04,.83,.35,-.15,1.0, q*.1,-.05,1, 0,-1,.1],
   'chest':[.265,-.09,.79,.13,-.235,.865, -q,.24,.30, 0,1,.05],'offer':[.29,-.05,.80,.33,-.18,.87, q*.25,-.7,.35, 0,-.2,1]}[n]
blink=lambda t,ph:1-max(0,1-abs(((t+ph)%3.3)-.11)/.11)
fw=[d for d in DOLLS[:3]];bgd=DOLLS[3:]
def frame(t):
    T=t if SH=='s4' else t+8.5
    if SH=='s4':
        yaw=[key(t,[(0,.14),(.6,.14),(1.2,.34),(3.6,.34),(4.4,.05)]),key(t,[(0,0),(.7,0),(1.3,-.38),(3.0,-.38),(3.7,.38),(4.6,.38),(5.4,0)]),key(t,[(0,-.12),(.8,-.12),(1.5,-.36),(4.2,-.36),(5.0,-.06)])]
        pit=[key(t,[(0,0),(5.2,0),(6.2,-.20)])+.05*math.sin(t*5)*sm(1,1.4,t)*(1-sm(3.4,4,t)),key(t,[(0,0),(5.5,0),(6.5,-.22)])+.07*math.sin(t*6)*sm(2.6,2.9,t)*(1-sm(3.6,4,t)),key(t,[(0,0),(5.3,0),(6.3,-.19)])]
        kr=[[ (0,'rest')],[(0,'rest')],[(0,'rest'),(3.0,'rest'),(3.8,'offer'),(4.8,'offer'),(5.8,'chest')]]
        kl=[[(0,'rest'),(.7,'rest'),(1.5,'raise'),(3.8,'raise'),(5.0,'chest')],None,[(0,'rest')]]
    else:
        yaw=[.05+.03*math.sin(t),.02*math.sin(t*.8),-.06-.03*math.sin(t*.9)];k=key(t,[(0,-.05),(1.2,-.05),(2.6,-.25)]);pit=[k,k*1.1,k*.95]
        kr=[[(0,'rest')],[(0,'rest')],[(0,'chest'),(DUR,'chest')]];kl=[[(0,'chest'),(DUR,'chest')],None,[(0,'rest')]]
    for i,D in enumerate(fw):
        g=D['g'];s=D['o'].get('s',1);ph=i*1.9;g.scale=(s,s,s*(1+.007*math.sin(T*2.1+ph)));g.rotation_euler=(.012*math.sin(T*1.1+ph),.016*math.sin(T*.9+ph*2),D['rz']+.35*float(yaw[i])*.4+.02*math.sin(T*.7+ph))
        D['h'].rotation_euler=(float(pit[i])+.015*math.sin(T*1.3+ph),.05*math.sin(T*.8+ph),float(yaw[i])*.8)
        eyes(D,float(yaw[i])*.32,-float(pit[i])*.35,blink(T,ph))
        for j,(ks,q) in enumerate(((kr[i],-1),(kl[i],1))):
            if ks is None: continue
            v=key(t,[(a,pose(n,q)) for a,n in ks]);w=0
            if i==0 and j==1 and SH=='s4': w=sm(1.4,1.8,t)*(1-sm(3.5,4,t));v[6]+=.30*math.sin(t*8)*w;v[3]+=.022*math.sin(t*8-.5)*w
            b=.004*math.sin(T*2.1+ph);v[5]+=b;arm(D,j,v[:3],v[3:6],v[6:9],v[9:12])
    for i,D in enumerate(bgd):
        x,y,_=D['loc'];sp=.34;dirn=(1,-1)[i];g=D['g'];g.location=(x+(.0 if i==0 else -.05),y+dirn*sp*(T-6)*(1 if i==0 else -1)*-1,.022*abs(math.sin(T*4.4+i)));g.rotation_euler=(0,.035*math.sin(T*4.4+i),0 if i==0 else 3.14159);eyes(D,0,0,blink(T,i*1.3+.7))
    e=sm(0,1,t/DUR)
    if SH=='s4': loc,tg=(-.10+.16*e,-4.95+.42*e,1.12),(0,0,.93)
    else: loc,tg=(.14-.14*e,-3.55+.38*e,.92),(.02,0,1.10+.03*e)
    co.location=loc;co.rotation_euler=(Vector(tg)-Vector(loc)).to_track_quat('-Z','Y').to_euler();c.dof.focus_distance=(Vector(loc)-Vector((0,-.15,1.1))).length
    if SH=='s5':
        for D in fw: next(n for n in D['ge'].node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs['Emission Strength'].default_value=3.6+2.6*sm(1.2,3.4,t)
        bg.inputs[1].default_value=.30+.10*sm(1.2,3.6,t)
r.use_persistent_data=True;cy.max_bounces=4;cy.samples=6;cy.denoising_prefilter='FAST';cy.seed=3;cy.adaptive_threshold=.05;r.threads_mode='FIXED';r.threads=2
os.makedirs(SH,exist_ok=True)
n=int(DUR*fps);lst=[(int(round(t*fps)),t) for t in one] if one else [(i,i/fps) for i in range(part,n,parts)]
for i,t in lst:
    fn=f'{SH}/{i:04d}.png'
    if os.path.exists(fn) and not one: continue
    t0=time.time();frame(t);r.filepath=os.path.abspath(fn)[:-4]+'_t.png';bpy.ops.render.render(write_still=True);os.replace(r.filepath,fn);print('F',i,round(time.time()-t0,1),flush=True)
print('part done')
