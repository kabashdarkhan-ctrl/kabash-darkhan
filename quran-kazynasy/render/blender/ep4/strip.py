import sys,glob;from PIL import Image,ImageDraw
A=sys.argv[2:];W=384;H=216;c=6;S=Image.new('RGB',(c*W,len(A)*H))
for j,a in enumerate(A):
    for i in range(c):
        p=f'ep4/v/s_{a}_{i}.png'
        try: im=Image.open(p).convert('RGB').resize((W,H));ImageDraw.Draw(im).text((4,2),f'{a} {i}',fill=(255,30,30));S.paste(im,(i*W,j*H))
        except FileNotFoundError: pass
S.save(sys.argv[1],quality=90)
