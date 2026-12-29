r=S.render;r.engine='CYCLES';cy=S.cycles;cy.device='CPU';cy.samples=int(os.environ.get('SPP',4));cy.use_adaptive_sampling=True;cy.adaptive_threshold=.05;cy.max_bounces=4;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.denoising_prefilter='FAST';cy.seed=3
r.resolution_x=int(os.environ.get('W',960));r.resolution_y=r.resolution_x*9//16;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.08;r.image_settings.file_format='PNG';r.use_persistent_data=True;r.threads_mode='FIXED';r.threads=int(os.environ.get('TH',2))
FPS=float(os.environ.get('FPS',12));D_='f%02d'%SH
finish(SH);cy.use_light_tree=False;cy.max_bounces=3;cy.diffuse_bounces=2;cy.glossy_bounces=1;cy.transmission_bounces=1;cy.transparent_max_bounces=(24 if 1 else 4)
if A[1]=='steps':
    import pickle;LOGGING[0]=True;C_=[];ids={}
    for q in range(int(DUR*50)):
        i0=len(LOG);frame(q/50);C_.append((q/50,tuple(co.location),tuple(co.matrix_world.to_3x3().col[0])))
    pickle.dump(([(t,ids.setdefault(k,len(ids)),*r_) for t,k,*r_ in LOG],C_),open(f'ep4/steps_{SH:02d}.pkl','wb'));json.dump(ELS,open(f'ep4/els_{SH}.json','w'));print('logged',len(LOG));sys.exit()
if A[1]=='still': lst=[(f'ep4/v/s_{SH:02d}_{i}.png',float(t)) for i,t in enumerate(A[2:])]
else: os.makedirs(D_,exist_ok=True);n=int(round(DUR*FPS))+1;CUT=json.load(open('cut.json')).get(str(SH),[0,DUR]) if False else [0,DUR];lst=[(f'{D_}/{i:04d}.png',i/FPS) for i in range(int(A[2]),n,int(A[3])) if CUT[0]-1.01/FPS<=i/FPS<=CUT[1]+1.01/FPS]
_c0=camera;_fr=[None]
FRAME=''
for fn,t in lst:
    if A[1]!='still' and os.path.exists(fn): continue
    t0=time.time();frame(t);[setattr(o,'rotation_euler',co.rotation_euler) for d_ in DUSTS for o in d_.o];_fr[0]=_fr[0] or (FRAME and frame_leaves(FRAME));r.filepath=os.path.abspath(fn)[:-4]+'_t.png';bpy.ops.render.render(write_still=True);os.replace(r.filepath,fn);print('F',fn,round(time.time()-t0,1),flush=True)
print('part done')
