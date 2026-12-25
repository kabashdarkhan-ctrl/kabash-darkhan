import sys,glob;from PIL import Image,ImageDraw
f=sorted(sum([glob.glob(f'ep3/v/s_{a}_*.png') for a in sys.argv[2:]],[]));c=3 if len(f)>4 else 2;W=640;H=360;S=Image.new('RGB',(c*W,-(-len(f)//c)*H))
for i,p in enumerate(f): im=Image.open(p).convert('RGB').resize((W,H));ImageDraw.Draw(im).text((6,4),p[8:-4],fill=(255,40,40));S.paste(im,(i%c*W,i//c*H))
S.save(sys.argv[1],quality=90)
