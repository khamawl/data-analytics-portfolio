"""Draw a labeled, zero-centered chart without a plotting server."""
from PIL import Image, ImageDraw, ImageFont

def bars(series, title, subtitle, path, signed=True, decimals=0):
    def font(size, bold=False):
        for face in (['arialbd.ttf', 'DejaVuSans-Bold.ttf'] if bold else ['arial.ttf', 'DejaVuSans.ttf']):
            try:
                return ImageFont.truetype(face, size)
            except OSError:
                pass
        return ImageFont.load_default(size=size)

    ink, muted = '#162D40', '#476074'
    img = Image.new('RGB', (1050, 180 + 60 * len(series)), 'white')
    draw = ImageDraw.Draw(img)
    draw.text((22, 12), title, font=font(37, True), fill=ink)
    draw.text((23, 67), subtitle, font=font(22), fill=muted)
    zero, scale = 625, 268 / max(series.abs().max(), 1e-9)
    for i, (label, v) in enumerate(series.items()):
        y = 146 + i * 60
        if i % 2 == 0:
            draw.rectangle((10, y-29, 1040, y+29), fill='#F3F6F8')
        draw.text((22, y), label, font=font(21), fill=ink, anchor='lm')
        x = zero + v * scale
        color = '#097769' if v >= 0 else '#B6472C'
        draw.rectangle((min(x, zero), y-13, max(x, zero), y+13), fill=color)
        draw.text((1016, y), f'{v:+,.{decimals}f}', anchor='rm', font=font(22, True), fill=color)
    draw.line((zero, 110, zero, y+30), fill=muted, width=2)
    draw.text((zero, y+44), '0', font=font(18), anchor='mm', fill=muted)
    img.save(path)
    return img
