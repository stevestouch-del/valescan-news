"""render.py + a 'screen' slide (real app screen in a phone frame). usage: render2.py slides.json bg.jpg"""
import sys, os, json
sys.path.insert(0,'/home/user/valescan-news/social')
import render as R
from PIL import Image, ImageDraw
def slide_screen(photo,s,n,total):
    img=R.bg_dim(photo); d=ImageDraw.Draw(img)
    y=130
    d.text((R.M,y),s['label'].upper(),font=R.label_font(32),fill=R.GOLD)
    d.line((R.M,y+60,R.M+90,y+60),fill=R.GOLD,width=5)
    f,lines,size=R.fit(d,s['body'],R.body_font,R.W-2*R.M,170,46,34,1.25)
    yy=R.draw_lines(d,(R.M,y+95),lines,f,size,R.IVORY,1.25)
    sc=Image.open(s['screen']).convert('RGB')
    if s.get('crop'): sc=sc.crop(tuple(s['crop']))
    top=int(yy+30); bottom=R.H-130
    h=bottom-top; w=int(sc.width*h/sc.height)
    if w>R.W-2*R.M: w=R.W-2*R.M; h=int(sc.height*w/sc.width)
    sc=sc.resize((w,h),Image.LANCZOS)
    x=(R.W-w)//2
    d.rounded_rectangle((x-14,top-14,x+w+14,top+h+14),radius=40,fill=(0,0,0),outline=R.GOLD_DARK,width=3)
    m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w,h),radius=28,fill=255)
    img.paste(sc,(x,top),m)
    if s.get('ring'):
        rx,ry,rw,rh=s['ring']  # fractions of screen
        d.rounded_rectangle((x+rx*w-8,top+ry*h-8,x+(rx+rw)*w+8,top+(ry+rh)*h+8),radius=18,outline=R.GOLD,width=6)
    R.footer(d,n,total)
    return img
R.RENDER['screen']=slide_screen
spec=json.load(open(sys.argv[1]))
photo=R.cover(Image.open(sys.argv[2]))
out=os.path.dirname(os.path.abspath(sys.argv[1]))
for i,s in enumerate(spec['slides'],1):
    img=R.RENDER[s['type']](photo,s,i,len(spec['slides']))
    assert img.size==(R.W,R.H)
    img.convert('RGB').save(os.path.join(out,f'{i:02d}.jpg'),'JPEG',quality=88,optimize=True)
print('ok',out,len(spec['slides']))
