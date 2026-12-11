import sys, os
sys.path.insert(0, '/home/user/scripts'); sys.argv=[sys.argv[0], '/tmp/x']
import giveaway as g
from render import *
OUT='/home/user/valescan-news/social/2026-12-22-giveaway-winners'; os.makedirs(OUT, exist_ok=True)
def c(d,t,f,y,col): d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=col)
img=g.base(5); d=ImageDraw.Draw(img)
sh=g.SHIELD.copy(); sh.thumbnail((200,200)); img.paste(sh,((W-sh.width)//2,130),sh)
pill(d,(W-d.textlength('GIVEAWAY RESULTS',font=label_font(30))-44)/2,370,'GIVEAWAY RESULTS')
c(d,'5 winners drawn',headline_font(92),470,IVORY)
c(d,'Lifetime ValeScan is on its way.',body_font(40),590,MUTED)
c(d,'Winners: check your DMs from us.',body_font(40),645,MUTED)
d.line((M+200,740,W-M-200,740),fill=GOLD,width=3)
c(d,"Didn't win this time?",headline_font(60),790,IVORY)
c(d,'First month free with code XMAS',headline_font(56),880,GOLD)
d.rounded_rectangle((M+60,980,W-M-60,1090),radius=55,fill=GOLD)
c(d,'valescan.app/r/xmas',label_font(52),1005,NAVY)
c(d,'Ends 24 Dec. We never ask for passwords or payment.',body_font(30),1135,MUTED)
footer(d,1,1,swipe=False)
img.save(OUT+'/01.jpg',quality=92)
