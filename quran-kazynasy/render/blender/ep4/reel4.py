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
# one continuous stretch of the story; (clip, clip start, audio start, length, [(subtitle, until absolute time)])
Y=f'{O}/yt-4.mp4'
seg=[(Y,85.18,85.18,6.70,[('Кенет Хызыр кемені тесіп тастады',87.66),('Мұса: «Адамдарын суға батырмақсың ба?»',91.90)]),
 (Y,130.12,130.12,21.35,[('Бірақ Хызыр алдымен үш істің де сырын ашты',134.00),('Бұл кеме кедейлердікі еді',139.90),('Ал алда кемелерді тартып алатын патша бар еді',144.95),
   ('«Әке, олар тесік кемені алмай кетті!»',148.20),('«Тақтайды жамап аламыз. Кемеміз өзімізде қалды!»',151.50)]),
 ('v3/reel_425.mp4',202.28-200.6667,202.28,4.45,[('Бүгінгі шығының сені үлкен апаттан сақтап тұрған болуы мүмкін',206.8)]),
 ('v3/e4_427.mp4',5.0,None,2.7,[('Толық оқиға каналда',999)])]
parts=[]
for i,(c,a,t,d,subs) in enumerate(seg):
    end=t is None; cards=[]; prev=0
    for j,(txt,until) in enumerate(subs):
        card(f'reel/c{i}_{j}.png',txt,end); to=d if j==len(subs)-1 else until-t
        cards.append((prev,to)); prev=to
    au=['-f','lavfi','-t',str(d),'-i','anullsrc=r=48000:cl=stereo'] if end else ['-ss',str(t),'-t',str(d),'-i',Y]
    g="[0:v]split[x][y];[x]scale=-2:1920,crop=1080:1920,gblur=sigma=40,eq=brightness=-0.18[bg];[y]scale=1920:1080,crop=1440:1080,scale=1080:810[fg];[bg][fg]overlay=0:555[m0];"
    for j,(f,to) in enumerate(cards): g+=f"[m{j}][{j+2}:v]overlay=enable='gte(t,{f})*lt(t,{to})'[m{j+1}];"
    g+=f"[m{len(cards)}]format=yuv420p[v];[1:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.06,afade=t=out:st={d-.12}:d=0.12[a]"
    inp=[]
    for j in range(len(cards)): inp+=['-i',f'reel/c{i}_{j}.png']
    run('-ss',str(a),'-t',str(d),'-i',c,*au,*inp,'-filter_complex',g,'-map','[v]','-map','[a]','-t',str(d),'-r','24','-c:v','libx264','-crf','19','-c:a','aac','-b:a','192k',f'reel/p{i}.mp4')
    parts.append(f"file 'p{i}.mp4'")
open('reel/l.txt','w').write('\n'.join(parts))
run('-f','concat','-safe','0','-i','reel/l.txt','-c','copy','-movflags','+faststart',f'{O}/4-seriya-reels-synaq.mp4')
