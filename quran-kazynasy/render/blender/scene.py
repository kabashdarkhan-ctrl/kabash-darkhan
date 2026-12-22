import sys,time;sys.path.insert(0,'.')
from ch import *
a=sys.argv[1:];style,shot,spp,W=a[0],a[1],int(a[2]),int(a[3])
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
NIGHT=style=='D';ST={'D':dict(eye=1.12,hs=.262,hz=1.50,lash=1.1,open=.94),'A':dict(eye=1.12,hs=.262,hz=1.50,lash=1.1,open=.94),            # feature-film family look
    'B':dict(eye=.80,hs=.178,hz=1.415,lash=.7,open=.84),                # near-realistic proportions
    'C':dict(eye=1.05,hs=.275,hz=1.51,felt=True,open=1.)}[style]        # felt puppets
ST['res']=150 if W>900 else 120
P=[dict(skin='#c98f66',iris='#6a3d1c',mel=.93,tunic='#e9dcc0',cloak='#1f6a4c',seed=1,s=1.0,laugh=1.,arms=[None,[(.172,0,1.135),(.355,-.05,.955),(.44,-.13,1.16)]],curl=[.35,.12],part=.8,len=1.0,gaze=(.16,0),hrot=(0,0,.1)),
   dict(skin='#b57a50',iris='#4d6a3c',mel=.97,tunic='#d9b98a',cloak='#2c4a8c',seed=2,s=.9,laugh=.75,arms=[None,[(.172,0,1.135),(.29,-.04,.94),(.125,-.235,.965)]],curl=[.35,.8],part=-.7,len=.9,bag=True,smile=1.25,nose=.9),
   dict(skin='#8a5636',iris='#4a2814',mel=.86,red=.6,tunic='#eee3cf',cloak='#a8402a',seed=3,s=1.03,arms=[[(.172,0,1.135),(.31,-.05,.93),(.40,-.17,1.03)],None],curl=[.2,.35],curly=True,jaw=1.08,gaze=(-.16,0),hrot=(0,0,-.1))]
def boxm(l,sz,mat,bev=.05):
    bpy.ops.mesh.primitive_cube_add(size=1,location=l);o=bpy.context.object;o.scale=sz;bpy.ops.object.transform_apply(location=False,rotation=False);b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=4;o.data.materials.append(mat);o.data.shade_smooth();return o
walls=[plain(c,.92,3.,.5,.2,.05) for c in('#d8b98c','#c9a272','#e2cba4','#b98d60')];wood=plain('#5a3a22',.7,14,.5);dark=plain('#1c120c',.9)
random.seed(5);o1=plain('#d9702a',.45,18,.15);o2=plain('#a92b2b',.35,18,.1)
for sd in(-1,1):
    y=-1.
    for i in range(7):
        w=random.uniform(2.6,3.6);h=random.uniform(2.6,4.6);x=sd*(random.uniform(2.5,2.9)+1.5+ (0 if i else .4));m=walls[(i+(sd>0)*2)%4]
        boxm((x,y+w/2,h/2),(3,w-.04,h),m,.07);boxm((x,y+w/2,h+.06),(3.16,w+.1,.2),walls[(i+1)%4],.05)
        fx=x-sd*1.5
        boxm((fx,y+w*.3,h*.66),(.12,.5,.62),dark,.02);boxm((fx-sd*.04,y+w*.3,h*.66-.36),(.22,.7,.08),wood,.015)
        if i%2==0: boxm((fx,y+w*.7,1.),(.14,.86,2.),wood,.06)
        for k in range(4): boxm((fx-sd*.12,y+.4+k*(w-.8)/3,h-.3),(.4,.1,.1),wood,.03)
        if i%3==1:
            bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,radius=1.1,location=(x,y+w/2,h+.1));bpy.context.object.data.materials.append(walls[2]);bpy.context.object.data.shade_smooth()
        y+=w
for x in(-1.5,1.7):
    bpy.ops.mesh.primitive_cylinder_add(vertices=48,radius=.75,depth=8,location=(x,23,4));bpy.context.object.data.materials.append(walls[1]);bpy.ops.mesh.primitive_cone_add(vertices=48,radius1=1,depth=1.5,location=(x,23,8.7));bpy.context.object.data.materials.append(plain('#9a4a2c',.8))
# ground, hills
g=np.mgrid[-60:60:240j,-14:90:240j].reshape(2,-1).T;z=.035*np.sin(g[:,0]*1.3+np.sin(g[:,1]*.9))*np.cos(g[:,1]*1.1)*(np.hypot(g[:,0],g[:,1])>1.5)
idx=np.arange(240*240).reshape(240,240);F=np.stack([idx[:-1,:-1],idx[1:,:-1],idx[1:,1:],idx[:-1,1:]],-1).reshape(-1,4)
poly('ground',np.column_stack([g,z]),F,plain('#cfa06a',.95,5,.6,.22,.04))
gg=np.mgrid[-90:90:200j,45:120:120j].reshape(2,-1).T;hh=np.zeros(len(gg))
for k in range(14):
    c=(random.uniform(-80,80),random.uniform(65,105));hh=np.maximum(hh,random.uniform(12,24)*np.exp(-np.hypot((gg[:,0]-c[0])/11,(gg[:,1]-c[1])/11)**1.3))
hh+=np.sin(gg[:,0]*.7+gg[:,1]*.4)*.7*(hh>1)-.3;idx=np.arange(200*120).reshape(200,120);poly('hills',np.column_stack([gg,hh]),np.stack([idx[:-1,:-1],idx[1:,:-1],idx[1:,1:],idx[:-1,1:]],-1).reshape(-1,4),plain('#b58a68',.95,.6,.6,.2,.4))
for i in range(60):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=random.uniform(.015,.06),location=(random.choice([-1,1])*random.uniform(.7,2.4),random.uniform(-1.5,8),.0));o=bpy.context.object;o.scale=(1,.8,.6);o.data.materials.append(walls[3]);o.data.shade_smooth()
# street life
from ch import lathe
def pot(x,y,sc,c):
    o=lathe('pot',[(0,.12,1),(.08,.2,1),(.3,.27,1),(.5,.17,1),(.56,.12,1),(.62,.15,1),(.64,.13,1)],plain(c,.7,14,.35),na=64,nz=60,yr=1,thick=.015);o.location=(x,y,0);o.scale=(sc,)*3
for x,y,q,c in((-1.75,.6,.9,'#a8552f'),(-2.0,1.15,1.25,'#8d4527'),(1.85,1.3,1.1,'#b0683a'),(1.6,1.9,.7,'#7d4128'),(-1.7,4.4,1.3,'#a8552f')): pot(x,y,q,c)
leaf=plain('#4f7a2e',.5,8,.2)
for x,y,z,n in((-2.0,1.15,.75,46),(1.85,1.3,.68,40),(-2.25,5.,.0,60)):
    for k in range(n):
        an=random.uniform(0,6.28);l=random.uniform(.25,.6);t=np.linspace(0,1,8);cx=np.cos(an)*l*t;cy_=np.sin(an)*l*t;cz=.75*l*t*2-(l*1.5)*t**2+.12*t;wd=.035*np.sin(t*2.9+.12);V=np.concatenate([np.column_stack([cx-np.sin(an)*wd,cy_+np.cos(an)*wd,cz]),np.column_stack([cx+np.sin(an)*wd,cy_-np.cos(an)*wd,cz])])+[x,y,z];poly('leaf',V,np.array([(i,i+1,i+9,i+8) for i in range(7)]),leaf)
for sd,y,c in((-1,2.6,'#b5402c'),(1,3.6,'#2f7f86'),(-1,7.5,'#d79a34')):
    gx,gy=np.mgrid[0:1:40j,0:1:60j];ix=np.arange(2400).reshape(40,60);V=np.column_stack([(sd*(2.55-1.35*gx)).ravel(),(y+2.*gy).ravel(),(2.35-.5*gx-.10*np.sin(gx*3.14)+.03*np.sin(gy*22)*gx).ravel()]);o=poly('awn',V,np.stack([ix[:-1,:-1],ix[1:,:-1],ix[1:,1:],ix[:-1,1:]],-1).reshape(-1,4),cloth(c));m=o.modifiers.new('t','SOLIDIFY');m.thickness=.02
    for q in(0,2.): boxm((sd*1.22,y+q,.93),(.07,.07,1.86),wood,.015)
    boxm((sd*1.75,y+1,.45),(.8,1.7,.9),wood,.03)
    for k in range(26): bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=12,radius=random.uniform(.06,.085),location=(sd*random.uniform(1.42,2.05),y+random.uniform(.25,1.75),.97+random.uniform(0,.06)));bpy.context.object.data.materials.append(walls[0] if 0 else (o1 if k%2 else o2) if 'o1' in globals() else leaf);bpy.context.object.data.shade_smooth()
solo=shot=='close'
pos=[(-.74,.05,0),(.02,.12,0),(.78,.02,0)];rz=[.32,0,-.32]
t0=time.time()
for i in ([0] if solo else range(3)): person(P[i],ST,pos[i] if not solo else (0,0,0),rz[i] if not solo else .1)
if not solo:
    for (x,y,a_),c in zip(((-.75,6.2,.5),(.85,8.2,-2.8),(-.2,10.5,2.6)),('#8a6a4a','#5f4f7f','#3f7272')): person(dict(P[int(y)%3],cloak=c,seed=int(y*3),hrot=(0,0,0),laugh=None,bag=False),dict(ST,res=70,nh=5000,felt=False),(x,y,0),a_)
print('built',round(time.time()-t0,1))
# light
w=bpy.data.worlds.new('w');S.world=w
try:w.use_nodes=True
except Exception:pass
nt_=w.node_tree;bg=next(n for n in nt_.nodes if n.type=='BACKGROUND');sk=nt_.nodes.new('ShaderNodeTexSky');sk.sky_type='MULTIPLE_SCATTERING';sk.sun_disc=False;sk.sun_elevation=math.radians(32);sk.sun_rotation=math.radians(230);nt_.links.new(sk.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=.16
def L(ty,loc,tgt,e,col,size):
    d=bpy.data.lights.new('l',ty);d.energy=e;d.color=col
    if ty=='SUN':d.angle=size
    else:d.size=size
    o=bpy.data.objects.new('l',d);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
L('SUN',(-5,-7,8),(0,0,1),3.6,(1,.84,.64),.03);L('AREA',(2.4,-2.2,2.5),(0,0,1.3),32,(1,.82,.7),1.1);L('AREA',(1.6,2.4,2.9),(0,0,1.4),110,(1,.72,.42),1.2)
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(co);S.camera=co
hz=ST['hz']
if solo: loc,tg,c.lens=(.12,-1.95,hz+.02),(0,0,hz-.045),60
else: loc,tg,c.lens=(.0,-4.9,1.12),(0,0,.93 if style!='B' else .86),47
co.location=loc;co.rotation_euler=(Vector(tg)-Vector(loc)).to_track_quat('-Z','Y').to_euler();c.dof.use_dof=True;c.dof.focus_distance=(Vector(loc)-Vector(tg)).length-.2;c.dof.aperture_fstop=2.8 if solo else 2.
if NIGHT:
    sk.sun_elevation=math.radians(3);sk.sun_rotation=math.radians(25);bg.inputs[1].default_value=.26
    for o in [o for o in bpy.data.objects if o.type=='LIGHT']: bpy.data.objects.remove(o)
    L('SUN',(3,9,2.6),(0,0,1),5.5,(1,.5,.2),.02);L('AREA',(-1.6,-2.6,2.0),(0,0,1.25),42,(1,.62,.36),1.);L('AREA',(2.6,-2,2.4),(0,0,1.2),18,(.5,.62,1),2.)
r=S.render;r.engine='CYCLES';cy=S.cycles;cy.device='CPU';cy.samples=spp;cy.use_adaptive_sampling=True;cy.adaptive_threshold=.03;cy.max_bounces=6;cy.use_denoising=True
try:cy.denoiser='OPENIMAGEDENOISE'
except Exception as e:print('dn',e)
r.resolution_x=W;r.resolution_y=W*9//16;S.view_settings.view_transform='AgX'
try:S.view_settings.look='AgX - Medium High Contrast'
except Exception as e:print(e)
S.view_settings.exposure=.08;r.image_settings.file_format='PNG';r.filepath=f'./{style}_{shot}.png'
t0=time.time();bpy.ops.render.render(write_still=True);print('rendered',round(time.time()-t0,1))
