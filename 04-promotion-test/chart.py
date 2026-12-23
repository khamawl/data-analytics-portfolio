from PIL import Image,ImageDraw,ImageFont

def font(size, bold=False):
    for face in (['arialbd.ttf','DejaVuSans-Bold.ttf'] if bold else ['arial.ttf','DejaVuSans.ttf']):
        try:
            return ImageFont.truetype(face,size)
        except OSError:
            pass
    return ImageFont.load_default(size=size)

ink,teal,rust,grey = '#122B42','#087C73','#AD462B','#536C83'

def draw(table,required,path):
    img=Image.new('RGB',(1080,460),'white')
    d=ImageDraw.Draw(img)
    def label(x,y,s,c=ink,size=20,b=False,anchor='lm'):
        d.text((x,y),s,font=font(size,b),fill=c,anchor=anchor)
    label(24,42,'Higher conversion still falls short of break-even',size=38,b=True)
    label(24,92,'Evaluation sample   /   lift in percentage points   /   95% intervals',grey,23)
    x=lambda v: 225+v*33000
    for i in range(6):
        u=x(i*.005)
        d.line((u,161,u,365),fill='#D4DEE2',width=2)
        label(u,389,f'{i*.5:.1f}',grey,anchor='mm')
    u=x(required)
    d.line((u,161,u,365),fill=rust,width=3)
    label(u,137,'Break-even  1.50 pp',rust,22,True,'mm')
    for i,(name,r) in enumerate(table.iterrows()):
        y=208+106*i
        label(24,y,name,ink,23,True)
        label(24,y+28,f'n = {int(r.n):,}',grey)
        d.line((x(r.low),y,x(r.high),y),fill=teal,width=6)
        for z in [r.low,r.high]:
            d.line((x(z),y-11,x(z),y+11),fill=teal,width=4)
        a=x(r.lift)
        d.ellipse((a-10,y-10,a+10,y+10),fill=ink)
        label(a,y-27,f'{r.lift*100:.2f}',ink,21,True,'mm')
    label(24,435,'Assumes $10 revenue per purchase and $0.15 per send. Product costs excluded.',grey)
    img.save(path)
    return img
