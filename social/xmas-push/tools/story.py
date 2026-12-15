import sys; sys.path.insert(0,'/home/user/valescan-news/social'); sys.path.insert(0,'/tmp/gc')
import render as R; from bokeh import bokeh
from PIL import Image, ImageDraw, ImageFilter
W,H=1080,1920
def centre(d,t,f,y,fill): d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=fill)
sc=Image.open('/mnt/project-files/app-screens/11-bluetooth-scan.jpg').convert('RGB').crop((0,520,512,1536))
for day in range(15,25):
    n=24-day+1
    img=bokeh(W,H,100+day); shade=Image.new('RGB',(W,H),R.NAVY)
    g=Image.new('L',(1,H)); [g.putpixel((0,y),int(90+120*(y/H))) for y in range(H)]
    img.paste(shade,(0,0),g.resize((W,H)))
    d=ImageDraw.Draw(img)
    big = 'LAST DAY' if n==1 else f'{n} DAYS LEFT'
    f=R.label_font(40); t='CHRISTMAS OFFER'; tw=d.textlength(t,font=f)
    d.rounded_rectangle(((W-tw)/2-30,250,(W+tw)/2+30,320),radius=35,fill=R.GOLD); centre(d,t,f,262,R.NAVY)
    centre(d,big,R.headline_font(120),350,R.IVORY)
    centre(d,'One month of ValeScan free',R.body_font(52),530,R.GOLD)
    centre(d,'with code XMAS',R.body_font(52),598,R.GOLD)
    w=330; h=int(sc.height*w/sc.width); s2=sc.resize((w,h),Image.LANCZOS); x=(W-w)//2; top=700
    d.rounded_rectangle((x-12,top-12,x+w+12,top+h+12),radius=36,fill=(0,0,0),outline=R.GOLD_DARK,width=3)
    m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w,h),radius=26,fill=255); img.paste(s2,(x,top),m)
    d.rounded_rectangle((x+0.04*w-6,top+0.661*h-6,x+0.96*w+6,top+0.761*h+6),radius=14,outline=R.GOLD,width=5)
    y=top+h+50
    centre(d,'Find AirTags and hidden trackers.',R.body_font(40),y,R.IVORY)
    lf=R.label_font(50); link='valescan.app/r/xmas'; tw=d.textlength(link,font=lf)
    d.rounded_rectangle(((W-tw)/2-40,y+80,(W+tw)/2+40,y+172),radius=46,outline=R.GOLD,width=4); centre(d,link,lf,y+98,R.GOLD)
    centre(d,'No ads, no account. iPhone and Android.',R.body_font(32),y+205,R.MUTED)
    img.save(f'/tmp/gc/st/s{day}.jpg',quality=90)
print('ok')
