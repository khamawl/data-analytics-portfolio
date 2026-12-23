from PIL import Image,ImageDraw,ImageFont

def font(size, bold=False):
    for face in (['arialbd.ttf','DejaVuSans-Bold.ttf'] if bold else ['arial.ttf','DejaVuSans.ttf']):
        try:
            return ImageFont.truetype(face,size)
        except OSError:
            pass
    return ImageFont.load_default(size=size)

ink,teal,rust,grey = '#122B42','#087C73','#AD462B','#536C83'

def draw(groups,path):
    img=Image.new('RGB',(1080,590),'white')
    d=ImageDraw.Draw(img)
    def label(x,y,s,c=ink,size=21,b=False):
        d.text((x,y),s,font=font(size,b),fill=c,anchor='lm')
    label(24,40,'A small group accounts for two in five sales dollars',size=36,b=True)
    label(24,94,'CDNOW   /   23,570 buyers acquired in Q1 1997   /   revenue on days 90–179',grey)
    for x,c,txt in [(24,grey,'Share of buyers'),(265,teal,'Share of subsequent sales')]:
        d.rectangle((x,130,x+22,145),fill=c)
        label(x+32,137,txt,c,b=True)
    for i,(name,row) in enumerate(groups.iterrows()):
        y=208+78*i
        label(24,y,name,b=True)
        for j,(key,c) in enumerate([('buyer_share',grey),('sales_share',teal)]):
            n=row[key]
            v=y-13+j*26
            x=303+1090*n
            d.rectangle((303,v-9,x,v+9),fill=c)
            label(x+10,v,f'{n:.1%}',c,b=True)
    img.save(path)
    return img
