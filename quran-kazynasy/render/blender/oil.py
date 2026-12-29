import numpy as np
from skimage import io,color,filters
from scipy.ndimage import uniform_filter,gaussian_filter,map_coordinates
im=io.imread('A_trio_hi.png')[...,:3]/255.;H,W,_=im.shape;rg=np.random.default_rng(2)
yy,xx=np.mgrid[:H,:W].astype(float);nx=gaussian_filter(rg.normal(size=(H,W)),5);ny=gaussian_filter(rg.normal(size=(H,W)),5);nx/=nx.std();ny/=ny.std()
im=np.stack([map_coordinates(im[...,c],[yy+ny*1.3,xx+nx*1.3],order=1,mode='nearest') for c in range(3)],-1)
def kuw(im,r):
    L=im@[.3,.59,.11];s=2*r+1;M=[];V=[]
    m=np.stack([uniform_filter(im[...,c],s) for c in range(3)],-1);l=uniform_filter(L,s);v=uniform_filter(L*L,s)-l*l
    for dy in(-r,r):
        for dx in(-r,r): M.append(np.roll(m,(dy,dx),(0,1)));V.append(np.roll(v,(dy,dx),(0,1)))
    M+= [np.roll(m,(0,r),(0,1)),np.roll(m,(0,-r),(0,1)),np.roll(m,(r,0),(0,1)),np.roll(m,(-r,0),(0,1))];V+=[np.roll(v,(0,r),(0,1)),np.roll(v,(0,-r),(0,1)),np.roll(v,(r,0),(0,1)),np.roll(v,(-r,0),(0,1))]
    w=1/(np.stack(V)+1e-5)**3;w/=w.sum(0);return (np.stack(M)*w[...,None]).sum(0)
a=kuw(im,4);b=kuw(im,2);d=gaussian_filter(np.abs(filters.sobel(im@[.3,.59,.11])),4);k=np.clip(d*14,0,1)[...,None];o=a*(1-k)+b*k
# brush relief along local orientation
L=gaussian_filter(o@[.3,.59,.11],2);gy,gx=np.gradient(L);S=[gaussian_filter(q,6) for q in(gx*gx,gy*gy,gx*gy)];th=.5*np.arctan2(2*S[2],S[0]-S[1])+np.pi/2;n=rg.normal(size=(H,W));n=gaussian_filter(n,.8);acc=np.zeros((H,W))
for t in range(-9,10): acc+=map_coordinates(n,[yy+np.sin(th)*t,xx+np.cos(th)*t],order=1,mode='nearest')
acc/=acc.std();rel=np.roll(acc,1,0)-np.roll(acc,-1,0);o=o*(1+.045*acc[...,None])+.028*rel[...,None]
h=color.rgb2hsv(np.clip(o,0,1));h[...,1]=np.clip(h[...,1]*1.22,0,1);io.imsave('J_trio.png',(color.hsv2rgb(h)*255).astype('uint8'))
