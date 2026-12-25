import subprocess,textwrap
from PIL import Image,ImageDraw,ImageFont
O='/home/user/kabash-darkhan/quran-kazynasy/output'
def run(*a): subprocess.run(['ffmpeg','-y','-loglevel','error',*a],check=True)
def fit(d,text,font,size,width):
    while True:
        f=ImageFont.truetype(font,size); lines=[]
        for para in text.split('\n'):
            line=''
            for w in para.split():
                t=(line+' '+w).strip()
                if d.textlength(t,font=f)>width and line: lines.append(line); line=w
                else: line=t
            lines.append(line)
        if len(lines)<=3 or size<40: return f,lines
        size-=4
def card(path,cap,end=False):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    def block(text,y,size,color,font='fonts/YesevaOne-Regular.ttf'):
        f,L=fit(d,text,font,size,940); h=int(f.size*1.3)
        for i,l in enumerate(L): d.text((540,y+(i-(len(L)-1)/2)*h),l,font=f,fill=color,anchor='mm',stroke_width=3,stroke_fill=(20,12,24,230))
    block('Кемеңді тесіп кетсе,\nрақмет айтар ма едің?',330,72,(255,244,220,255))
    block(cap,1500 if not end else 1540,62 if not end else 70,(255,214,128,255))
    if end: block('Құран қазынасы, 4-серия',1700,46,(255,244,220,255))
    im.save(path)
# (clip, shot-relative in, out, absolute audio start, caption)
seg=[('v3/reel_402.mp4',0.55,4.45,8.30,'«Неге дәл менің басыма келді?»'),
 ('v3/e4_411.mp4',0.60,7.20,85.18,'Кеме кенет тесілді'),
 ('v3/e4_418.mp4',0.55,5.25,134.97,'Бұл кеме кедейлердікі еді'),
 ('v3/e4_431.mp4',0.00,3.90,139.67,'Ал алда кемелерді тартып алатын патша бар еді'),
 ('v3/e4_419.mp4',0.40,3.35,144.98,'«Әке, олар тесік кемені алмай кетті!»'),
 ('v3/reel_425.mp4',0.40,6.05,201.07,'Бүгінгі шығының сені үлкен апаттан сақтап тұрған болуы мүмкін')]
seg.append(('v3/e4_427.mp4',5.0,7.8,None,'Толық оқиға каналда'))
parts=[]
for i,(c,a,b,t,cap) in enumerate(seg):
    d=b-a; card(f'reel/c{i}.png',cap,t is None)
    au=['-ss',str(t),'-t',str(d),'-i',f'{O}/yt-4.mp4'] if t is not None else ['-f','lavfi','-t',str(d),'-i','anullsrc=r=48000:cl=stereo']
    run('-ss',str(a),'-t',str(d),'-i',c,*au,'-i',f'reel/c{i}.png','-filter_complex',
        "[0:v]split[x][y];[x]scale=-2:1920,crop=1080:1920,gblur=sigma=40,eq=brightness=-0.18[bg];[y]crop=1440:1080,scale=1080:810[fg];[bg][fg]overlay=0:555[m];[m][2:v]overlay,format=yuv420p[v];"
        f"[1:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.08,afade=t=out:st={d-.15}:d=0.15[a]",
        '-map','[v]','-map','[a]','-t',str(d),'-r','24','-c:v','libx264','-crf','19','-c:a','aac','-b:a','192k',f'reel/p{i}.mp4')
    parts.append(f"file 'p{i}.mp4'")
open('reel/l.txt','w').write('\n'.join(parts))
run('-f','concat','-safe','0','-i','reel/l.txt','-c','copy','-movflags','+faststart',f'{O}/4-seriya-reels-synaq.mp4')
