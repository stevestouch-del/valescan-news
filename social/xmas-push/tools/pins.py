import sys; sys.path.insert(0,'/home/user/valescan-news/social'); sys.path.insert(0,'/tmp/gc')
import render as R; from bokeh import bokeh
from PIL import Image, ImageDraw
W,H=1000,1500
S='/mnt/project-files/app-screens/'
P=[('p1','Christmas gift check','5 Christmas gifts a tracker fits inside','Soft toys, bags, wallets, coats, keyrings. How to check them in 2 minutes.','bt'),
('p2','Christmas gift check','Bought gifts second-hand? Check them for a tracker','Vinted, eBay and Marketplace finds can arrive with an old tag inside.','bt'),
('p3','Christmas tech','Smart home gifts: who else can see your camera?','Set up new cameras, doorbells and speakers safely.','none'),
('p4','Christmas tech','Got AirTags for Christmas? Use them without setting off alerts','How to tag your keys and bags the right way.','bt'),
('p5','Save this','Tracker alert over Christmas? How to tell if it\'s innocent','What the alert means and what to do next.','bt'),
('p6','Christmas shopping','Packed car park? Check your car for a tracker before you drive home','The 2-minute check, spot by spot.','vc')]
def centre(d,t,f,y,fill): d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=fill)
for i,(pid,kick,head,sub,scr) in enumerate(P):
    img=bokeh(W,H,300+i); shade=Image.new('RGB',(W,H),R.NAVY)
    g=Image.new('L',(1,H)); [g.putpixel((0,y),int(110+130*(y/H))) for y in range(H)]
    img.paste(shade,(0,0),g.resize((W,H))); d=ImageDraw.Draw(img); M=70
    R.pill(d,M,90,kick.upper())
    f,lines,size=R.fit(d,head,R.headline_font,W-2*M,420,92,56,1.08)
    y=R.draw_lines(d,(M,180),lines,f,size,R.IVORY,1.08)+20
    f2,l2,s2=R.fit(d,sub,R.body_font,W-2*M,140,40,30,1.3)
    y=int(R.draw_lines(d,(M,y),l2,f2,s2,R.GOLD,1.3)+40)
    if scr!='none':
        if scr=='bt': sc=Image.open(S+'11-bluetooth-scan.jpg').convert('RGB').crop((0,520,512,1536)); ring=(0.661,0.1)
        else: sc=Image.open(S+'12-check-my-vehicle.jpg').convert('RGB').crop((512,60,1024,1300)); ring=None
        bottom=H-150; h=bottom-y; w=int(sc.width*h/sc.height)
        if w>560: w=560; h=int(sc.height*w/sc.width)
        sc=sc.resize((w,h),Image.LANCZOS); x=(W-w)//2
        d.rounded_rectangle((x-12,y-12,x+w+12,y+h+12),radius=36,fill=(0,0,0),outline=R.GOLD_DARK,width=3)
        m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w,h),radius=26,fill=255); img.paste(sc,(x,y),m)
        if ring: d.rounded_rectangle((x+0.04*w-6,y+ring[0]*h-6,x+0.96*w+6,y+(ring[0]+ring[1])*h+6),radius=14,outline=R.GOLD,width=5)
    else:
        sh=Image.open('/home/user/valescan-news/social/assets/shield.png').convert('RGBA'); sw=300
        sh=sh.resize((sw,int(sh.height*sw/sh.width))); img.paste(sh,((W-sw)//2,y+120),sh)
    centre(d,'valescan.app · Android & iPhone',R.label_font(36),H-100,R.GOLD)
    img.save(f'/tmp/gc/pins/{pid}.jpg',quality=90)
print('ok')
