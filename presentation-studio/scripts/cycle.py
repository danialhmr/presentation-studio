import math,sys
from PIL import Image, ImageDraw
def cycle(draw,out,n=32,ms=50):
    def pose(i):return (1-math.cos(math.pi*i/n))/2
    imgs=[draw(pose(i)) for i in range(n+1)]
    assert len({i.size for i in imgs})==1
    imgs+=imgs[-2:0:-1]
    imgs[0].save(out,save_all=True,append_images=imgs[1:],loop=0,duration=[1200 if i in (0,n) else ms for i in range(n*2)],disposal=2,optimize=False)
def draw(state):
    """A schematic new-to-full Moon, projected as horizontal chords."""
    im=Image.new("RGB",(480,480),"#0B0D16")
    d=ImageDraw.Draw(im)
    d.ellipse((40,40,440,440),fill="#252C40")
    for y in range(-200,201):
        r=math.sqrt(200**2-y*y)
        start=round(240+r*math.cos(math.pi*state))
        end=round(240+r)
        if end>start:d.line((start,240+y,end,240+y),fill="#FFE0B9")
    return im
if __name__=="__main__":cycle(draw,sys.argv[1])
