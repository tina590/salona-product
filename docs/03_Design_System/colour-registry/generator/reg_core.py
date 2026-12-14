from coloraide import Color
import math
def ok(h): return Color(h).convert('oklch')
def hexs(c): return c.convert('srgb').fit('srgb',method='oklch-chroma').to_string(hex=True,upper=True)
def lum(h):
    r,g,b=[int(h[i:i+2],16)/255 for i in (1,3,5)]
    f=lambda v: v/12.92 if v<=0.04045 else ((v+0.055)/1.055)**2.4
    return 0.2126*f(r)+0.7152*f(g)+0.0722*f(b)
def wcag(a,b):
    x,y=lum(a),lum(b); return (max(x,y)+.05)/(min(x,y)+.05)
def apca(txt,bg):
    def Y(h):
        r,g,b=[int(h[i:i+2],16)/255 for i in (1,3,5)]
        return 0.2126729*r**2.4+0.7151522*g**2.4+0.0721750*b**2.4
    t,b=Y(txt),Y(bg)
    bc=lambda y: y if y>0.022 else y+(0.022-y)**1.414
    t,b=bc(t),bc(b)
    if b>t:
        s=(b**0.56-t**0.57)*1.14; return 0 if s<0.1 else (s-0.027)*100
    s=(b**0.65-t**0.62)*1.14; return 0 if s>-0.1 else (s+0.027)*100
def maxc(L,h):
    lo,hi=0,0.4
    for _ in range(30):
        m=(lo+hi)/2
        if Color('oklch',[L,m,h]).in_gamut('srgb'): lo=m
        else: hi=m
    return lo
def ramp(anchor_hex,anchor_step,Ls,hue=None):
    a=ok(anchor_hex); L0,C0,H0=a.coords(); H=hue if hue is not None else H0
    prop=C0/maxc(L0,H)
    out={}
    for step,L in Ls.items():
        if step==anchor_step: out[step]=anchor_hex.upper(); continue
        c=maxc(L,H)*prop
        # soften extremes
        if L>0.93: c*=0.55
        elif L>0.88: c*=0.8
        if L<0.35: c*=0.85
        out[step]=hexs(Color('oklch',[L,c,H]))
    return out
def info(h):
    c=Color(h); r,g,b=[round(x*255) for x in c.coords()]
    hs=c.convert('hsl').coords(); o=c.convert('oklch').coords()
    hh=0 if math.isnan(hs[0]) else hs[0]; oh=0 if math.isnan(o[2]) else o[2]
    return {'hex':h.upper(),'rgb':f'rgb({r}, {g}, {b})','hsl':f'hsl({round(hh)} {round(hs[1]*100)}% {round(hs[2]*100)}%)','oklch':f'oklch({o[0]*100:.1f}% {o[1]:.3f} {oh:.1f})'}
def cvd(h,kind):
    if kind=='grayscale':
        c=Color(h).convert('oklab'); c['a']=0; c['b']=0; return c.convert('srgb').to_string(hex=True,upper=True)
    return Color(h).filter(kind).convert('srgb').fit('srgb').to_string(hex=True,upper=True)
def de(a,b): return Color(a).delta_e(b,method='ok')
