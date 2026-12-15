import random, sys
from PIL import Image, ImageDraw, ImageFilter
def bokeh(W,H,seed):
    random.seed(seed)
    base=Image.new('RGB',(W,H),(8,23,38))
    cols=[(241,170,54),(200,60,60),(247,243,234),(150,40,50),(230,200,150)]
    for blur,n,rmin,rmax,al in [(25,35,50,120,150),(8,60,15,45,190),(2,120,2,7,230)]:
        layer=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(layer)
        for _ in range(n):
            x=random.randint(-50,W+50); y=random.randint(-50,int(H*0.75)); r=random.randint(rmin,rmax)
            c=random.choice(cols); d.ellipse((x-r,y-r,x+r,y+r),fill=c+(random.randint(al//2,al),))
        layer=layer.filter(ImageFilter.GaussianBlur(blur))
        base.paste(layer,(0,0),layer)
    return base
if __name__=='__main__':
    bokeh(int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])).save(sys.argv[4],quality=92)
