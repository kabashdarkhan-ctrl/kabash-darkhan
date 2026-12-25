import sys,time;sys.path.insert(0,'.')
from ch import *
from doll import glow
a=sys.argv[1:];style,shot,spp,W=a[0],a[1],int(a[2]),int(a[3])
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
NIGHT=style=='D';ST={'N':dict(eye=1,hs=.27,hz=1.37),'E':dict(eye=1.2,hs=.42,hz=1.635,lash=1.1,open=.96),'F':dict(eye=1.05,hs=.285,hz=1.52,lash=0.01,open=.96,hr=7,nh=1500),'G':dict(eye=1.15,hs=.30,hz=1.535,lash=.6,open=.95,hr=6,nh=2600),'H':dict(eye=1.12,hs=.262,hz=1.50,lash=1.1,open=.94),'I':dict(eye=.95,hs=.275,hz=1.51,lash=0.01,open=.95,hr=8,nh=1200),'D':dict(eye=1.12,hs=.262,hz=1.50,lash=1.1,open=.94),'A':dict(eye=1.14,hs=.30,hz=1.505,lash=.5,open=.89),            # feature-film family look
    'B':dict(eye=.80,hs=.178,hz=1.415,lash=.7,open=.84),                # near-realistic proportions
    'C':dict(eye=1.05,hs=.275,hz=1.51,felt=True,open=1.)}[style]        # felt puppets
ST['res']=(200 if shot.startswith('close') else 165) if W>900 else 130
P=[dict(skin='#c98f66',iris='#6a3d1c',mel=.93,tunic='#e9dcc0',cloak='#1f6a4c',seed=1,s=1.0,laugh=1.,arms=[None,[(.172,0,1.135),(.345,-.04,.945),(.40,-.15,1.13)]],curl=[.38,.10],hdir=[None,(.12,-.05,1)],part=.8,len=1.0,gaze=(.10,0),hrot=(0,0,.1)),
   dict(skin='#bd8259',iris='#6b4a22',mel=.97,tunic='#d9b98a',cloak='#2c4a8c',seed=2,s=.88,band='#c9973f',laugh=.75,arms=[None,[(.172,0,1.135),(.29,-.04,.94),(.125,-.235,.965)]],curl=[.38,.62],part=-.7,len=.9,bag=True,smile=1.25,nose=.9),
   dict(skin='#8a5636',iris='#4a2814',mel=.86,red=.6,tunic='#eee3cf',cloak='#a8402a',seed=3,laugh=.6,s=1.0,arms=[[(.172,0,1.135),(.31,-.05,.93),(.40,-.17,1.03)],None],curl=[.16,.38],palm=[(.25,-.35,1),None],curly=True,jaw=1.08,gaze=(-.10,0),hrot=(0,0,-.1))]
import ch
def setm(k,f): setattr(ch,k,f);globals()[k]=f
def clay(col,vc=False,big=1.):
    m,t,b=nt('clay');b.inputs['Roughness'].default_value=.5;b.inputs['Subsurface Weight'].default_value=.15;b.inputs['Subsurface Scale'].default_value=.02
    c=N(t,'ShaderNodeTexCoord');geo=N(t,'ShaderNodeNewGeometry');n=N(t,'ShaderNodeTexNoise',_Scale=9/big,_Detail=2);w=N(t,'ShaderNodeTexWave',_Scale=70/big,_Distortion=14,_Detail=1);w.inputs['Detail Scale'].default_value=.12
    for q in(n,w): t.links.new(geo.outputs['Position'],q.inputs['Vector'])
    b1=N(t,'ShaderNodeBump',_Strength=.55,_Distance=.03*big);b2=N(t,'ShaderNodeBump',_Strength=.16,_Distance=.003*big);t.links.new(n.outputs[0],b1.inputs['Height']);t.links.new(w.outputs[1],b2.inputs['Height']);t.links.new(b1.outputs[0],b2.inputs['Normal']);t.links.new(b2.outputs[0],b.inputs['Normal'])
    if vc: a_=N(t,'ShaderNodeAttribute',attribute_name='Col');t.links.new(a_.outputs['Color'],b.inputs['Base Color'])
    else: varcol(t,b,c,n,col,.07)
    return m
def pastel(h,k=.34): 
    q=[int(h[i:i+2],16) for i in(1,3,5)];return '#%02x%02x%02x'%tuple(int(v*(1-k)+w*k) for v,w in zip(q,(255,238,232)))
def toy(col,vc=False,k=.34):
    m,t,b=nt('toy');b.inputs['Roughness'].default_value=.38;b.inputs['Coat Weight'].default_value=.35;b.inputs['Coat Roughness'].default_value=.2;b.inputs['Subsurface Weight'].default_value=.2;b.inputs['Subsurface Scale'].default_value=.02
    if vc: a_=N(t,'ShaderNodeAttribute',attribute_name='Col');t.links.new(a_.outputs['Color'],b.inputs['Base Color'])
    else: b.inputs['Base Color'].default_value=lin(pastel(col,k))+[1]
    return m
def woodm(col,vc=False,tint=.55):
    m,t,b=nt('wood');b.inputs['Roughness'].default_value=.42;b.inputs['Coat Weight'].default_value=.25;b.inputs['Coat Roughness'].default_value=.25
    g_=N(t,'ShaderNodeTexCoord');mp=N(t,'ShaderNodeMapping');mp.inputs['Scale'].default_value=(9,9,1.1);t.links.new(g_.outputs['Object'],mp.inputs['Vector']);n=N(t,'ShaderNodeTexNoise',_Scale=2.2,_Detail=9);n.inputs['Distortion'].default_value=1.4;t.links.new(mp.outputs[0],n.inputs['Vector'])
    rp=N(t,'ShaderNodeValToRGB');rp.color_ramp.elements[0].position=.36;rp.color_ramp.elements[1].position=.64;rp.color_ramp.elements[0].color=(.42,.36,.3,1);rp.color_ramp.elements[1].color=(1,1,1,1);t.links.new(n.outputs[0],rp.inputs[0])
    mx=N(t,'ShaderNodeVectorMath',operation='MULTIPLY');t.links.new(rp.outputs[0],mx.inputs[0])
    if vc: a_=N(t,'ShaderNodeAttribute',attribute_name='Col');t.links.new(a_.outputs['Color'],mx.inputs[1])
    else: mx.inputs[1].default_value=lin(col)[:3]
    t.links.new(mx.outputs[0],b.inputs['Base Color']);bp=N(t,'ShaderNodeBump',_Strength=.25,_Distance=.004);t.links.new(n.outputs[0],bp.inputs['Height']);t.links.new(bp.outputs[0],b.inputs['Normal']);return m
HC={.93:'#1d1512',.97:'#15100f',.86:'#33190e'}
if style in 'FGI':
    MATF={'F':clay,'G':toy,'I':woodm}[style]
    setm('skinmat',lambda:MATF(None,True));setm('cloth',lambda col,sc=1.,felt=False:MATF(col));setm('hairmat',lambda mel,red=.4,rough=.28:(toy(HC.get(mel,'#3a2418'),False,.06) if style=='G' else MATF(HC.get(mel,'#1d1512'))))
    pl=ch.plain;setm('plain',lambda col,rough=.6,scale=20,bump=.3,amt=.25,dist=.01:(clay(col,big=5 if rough>.89 else 1) if style=='F' else toy(col) if style=='G' else woodm(col)) )
if style=='E':
    for p_ in P: p_['s']*=.78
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
WHO={'close':0,'close2':1,'close3':2}.get(shot);solo=WHO is not None
pos=[(-.74,.05,0),(.02,.12,0),(.78,.02,0)];rz=[.32,0,-.32]
if style=='N':
    from doll import doll
    o1_=[dict(tunic='#f3e8d6',cloak='#1c5c46',seed=1,s=1.,hat='wrap',hatc='#f0e2c4',belt='#7a4c2c',gaze=(.10,0),hrot=(0,.05,.12),arms=[None,[(.30,-.04,.83),(.36,-.14,1.0)]],hdir=[None,(.1,-.05,1)],curl=[.35,.08]),
         dict(tunic='#ecd9b6',cloak='#264a88',seed=2,s=.88,hat='cap',hatc='#274070',hat2='#e2c27a',bag=True,belt='#6b4527',gaze=(0,.02),arms=[None,[(.245,-.06,.80),(.12,-.235,.80)]],curl=[.35,.6]),
         dict(tunic='#f6ecdc',cloak='#9a3524',seed=3,s=1.03,hat='tail',hatc='#bd8526',gaze=(-.10,0),hrot=(0,-.05,-.12),arms=[[(.29,-.05,.80),(.34,-.17,.88)],None],palm=[(.25,-.35,1),None],curl=[.12,.35])]
    pos=[(-.72,.05,0),(.02,-.05,0),(.74,.03,0)]
    for i in ([WHO] if solo else range(3)): doll(o1_[i],(0,0,0) if solo else pos[i],.1 if solo else rz[i])
    if not solo:
        for (x,y,a_),c in zip(((-.8,5.6,.4),(.8,7.4,-2.8)),('#a8794c','#7a6a9c')): doll(dict(tunic='#eadcc4',cloak=c,seed=y,hat='wrap',hatc='#e9dcc0'),(x,y,0),a_)
    P=[dict(s=k) for k in(1.,.88,1.03)]
t0=time.time()
for i in [] if style=='N' else ([WHO] if solo else range(3)): person(P[i],ST,pos[i] if not solo else (0,0,0),rz[i] if not solo else .1)
if not solo and style!='N':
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
L('SUN',(-5,-7,8),(0,0,1),3.4,(1,.84,.64),.03);L('AREA',(2.4,-2.2,2.5),(0,0,1.3),32,(1,.82,.7),1.1);L('AREA',(1.6,2.4,2.9),(0,0,1.4),110,(1,.72,.42),1.2)
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(co);S.camera=co
hz=ST['hz']*(P[WHO]['s'] if solo else 1)
if solo: loc,tg,c.lens=(.12,-1.95,hz+.02),(0,0,hz-.045),60
else: loc,tg,c.lens=(.0,-4.9,1.12),(0,0,.93 if style!='B' else .86),47
co.location=loc;co.rotation_euler=(Vector(tg)-Vector(loc)).to_track_quat('-Z','Y').to_euler();c.dof.use_dof=True;c.dof.focus_distance=(Vector(loc)-Vector(tg)).length-.2;c.dof.aperture_fstop=2.8 if solo else 2.
if NIGHT:
    sk.sun_elevation=math.radians(3);sk.sun_rotation=math.radians(25);bg.inputs[1].default_value=.26
    for o in [o for o in bpy.data.objects if o.type=='LIGHT']: bpy.data.objects.remove(o)
    L('SUN',(3,9,2.6),(0,0,1),5.5,(1,.5,.2),.02);L('AREA',(-1.6,-2.6,2.0),(0,0,1.25),42,(1,.62,.36),1.);L('AREA',(2.6,-2,2.4),(0,0,1.2),18,(.5,.62,1),2.)
if style=='H':
    nt_.links.remove(bg.inputs[0].links[0]);bg.inputs[0].default_value=(.035,.075,.22,1);bg.inputs[1].default_value=.55
    tc=nt_.nodes.new('ShaderNodeTexCoord');vo=nt_.nodes.new('ShaderNodeTexVoronoi');vo.inputs['Scale'].default_value=230;rp=nt_.nodes.new('ShaderNodeValToRGB');rp.color_ramp.elements[0].position=.05;rp.color_ramp.elements[0].color=(9,8.5,7,1);rp.color_ramp.elements[1].position=.12;rp.color_ramp.elements[1].color=(.035,.075,.22,1);nt_.links.new(tc.outputs['Generated'],vo.inputs['Vector']);nt_.links.new(vo.outputs['Distance'],rp.inputs[0]);nt_.links.new(rp.outputs[0],bg.inputs[0])
    for o in [o for o in bpy.data.objects if o.type=='LIGHT']: bpy.data.objects.remove(o)
    L('SUN',(-4,5,8),(0,0,1),.55,(.45,.6,1),.02);L('AREA',(.9,-2.6,1.7),(0,0,1.35),95,(1,.66,.4),.8);L('AREA',(-2.4,-1.8,2.2),(0,0,1.2),30,(.5,.65,1),1.5);L('AREA',(0,2.2,2.6),(0,0,1.4),45,(.5,.65,1),1.)
    em,et,eb=nt('glow');eb.inputs['Emission Color'].default_value=(1,.5,.16,1);eb.inputs['Emission Strength'].default_value=9
    for x,y,z in((-1.32,1.5,1.95),(1.34,2.6,1.95),(-1.3,5,2.0),(1.3,6.5,2.0),(-1.25,9,2.),(1.28,11,2.)):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=16,radius=.085,location=(x,y,z));bpy.context.object.scale=(1,1,1.35);bpy.context.object.data.materials.append(em);boxm((x,y,z+.15),(.13,.13,.05),dark,.01);boxm((x,y,z-.14),(.12,.12,.04),dark,.01);boxm((x,y,z+.5),(.015,.015,.65),dark,.003)
        d=bpy.data.lights.new('p','POINT');d.energy=26;d.color=(1,.55,.22);d.shadow_soft_size=.1;o=bpy.data.objects.new('p',d);bpy.context.collection.objects.link(o);o.location=(x*.86,y-.12,z)
if style=='N':
    for o in [o for o in bpy.data.objects if o.type=='LIGHT']: bpy.data.objects.remove(o)
    sk.sun_elevation=math.radians(7);bg.inputs[1].default_value=.30
    L('SUN',(-4,-3.2,2.9),(0,0,1),2.7,(1,.64,.38),.06);L('AREA',(2.2,-3,2.4),(0,0,1.1),26,(1,.74,.55),2.2);L('AREA',(-1.8,2.6,2.8),(0,0,1.3),95,(1,.66,.40),1.4)
    em=glow((1,.55,.2),14)
    for x,y,z in((-1.32,1.5,1.95),(1.34,2.6,1.95),(-1.3,5,2.),(1.3,6.5,2.),(-1.25,9,2.),(1.28,11,2.)):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=16,radius=.08,location=(x,y,z));bpy.context.object.scale=(1,1,1.3);bpy.context.object.data.materials.append(em)
        for dz,w_ in((.13,.13),(-.12,.12)): boxm((x,y,z+dz),(w_,w_,.04),dark,.01)
        for ax_,ay_ in((-1,-1),(1,-1),(1,1),(-1,1)): boxm((x+ax_*.055,y+ay_*.055,z),(.01,.01,.24),dark,.002)
        boxm((x,y,z+.45),(.012,.012,.62),dark,.003);d=bpy.data.lights.new('p','POINT');d.energy=22;d.color=(1,.6,.28);d.shadow_soft_size=.1;o=bpy.data.objects.new('p',d);bpy.context.collection.objects.link(o);o.location=(x*.85,y-.15,z)
if style=='G': bg.inputs[1].default_value=.24
r=S.render;r.engine='CYCLES';cy=S.cycles;cy.device='CPU';cy.samples=spp;cy.use_adaptive_sampling=True;cy.adaptive_threshold=.03;cy.max_bounces=6;cy.use_denoising=True
try:cy.denoiser='OPENIMAGEDENOISE'
except Exception as e:print('dn',e)
r.resolution_x=W;r.resolution_y=W*9//16;S.view_settings.view_transform='AgX'
try:S.view_settings.look='AgX - Medium High Contrast'
except Exception as e:print(e)
S.view_settings.exposure=.08;r.image_settings.file_format='PNG';r.filepath=f'./{style}_{shot}.png'
t0=time.time();bpy.ops.render.render(write_still=True);print('rendered',round(time.time()-t0,1))
