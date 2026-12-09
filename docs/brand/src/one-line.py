import sys; sys.path.insert(0,sys.argv[1]); D=sys.argv[1]
from shape import shape
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import RecordingPen
INK,CREAM,AMB='#171412','#F3EDE4','#D9933F'
FL='M10 1C13 7 17 11 17 18a7 7 0 0 1-14 0C3 12 7 8 10 1Z'
LOOP='M7.5 27.5C3.5 24.5 2.5 18 6.5 12C8.5 9 10 5 10 0.5C12.5 6 17.5 11.5 17.5 18.5C17.5 25 13.5 29.5 9.5 29C6 28.5 5.5 24 8.5 21.5'
def toppoint(ff,name):
    gs=TTFont(ff).getGlyphSet(); rp=RecordingPen(); gs[name].draw(rp)
    pts=[p for op,args in rp.value for p in args if p is not None]
    return max(pts,key=lambda p:p[1])
def mark(ff,text,fg,flame='loop',fh=.30,gap=.07,slant=.18,sw=.026,lead=None,tail=None,pad=.12,under=None):
    r=shape(ff,text); u=r['upm']; i=[g for g in r['glyphs'] if g[1].startswith('dotlessi')][0]
    tx,ty=toppoint(ff,i[1]); cx=i[2]+tx; top=-ty
    h=fh*u; s=h/30; fy=top-gap*u-h; fx=cx+slant*(gap*u+h/2)-10*s
    if flame=='loop':
        fl=f'<path d="{LOOP}" transform="translate({fx:.1f} {fy:.1f}) scale({s:.3f})" fill="none" stroke="{AMB}" stroke-width="{sw*u/s:.2f}" stroke-linecap="round" stroke-linejoin="round"/>'
    elif flame=='fill':
        fl=f'<path d="{FL}" transform="translate({fx:.1f} {fy:.1f}) scale({s:.3f})" fill="{AMB}"/>'
    else:
        fl=f'<path d="{LOOP}" transform="translate({fx:.1f} {fy:.1f}) scale({s:.3f})" fill="none" stroke="{fg}" stroke-width="{sw*u/s:.2f}" stroke-linecap="round" stroke-linejoin="round"/><path d="{FL}" transform="translate({fx+5*s:.1f} {fy+12*s:.1f}) scale({s*.5:.3f})" fill="{AMB}"/>'
    x0,y0,x1,y1=r['bbox']; y0=min(y0,fy); extra=''
    if lead:
        ly,lx=lead; extra+=f'<path d="M{x0-lx*u:.0f} {ly*u:.0f} C{x0-lx*u*.4:.0f} {ly*u:.0f} {x0+0.02*u:.0f} {ly*u:.0f} {x0+0.06*u:.0f} {(ly-.05)*u:.0f}" fill="none" stroke="{fg}" stroke-width="{sw*u:.1f}" stroke-linecap="round"/>'; x0-=lx*u
    if tail:
        ty_,tl=tail; extra+=f'<path d="M{x1-0.05*u:.0f} {ty_*u:.0f} H{x1+tl*u:.0f}" fill="none" stroke="{fg}" stroke-width="{sw*u:.1f}" stroke-linecap="round"/>'; x1+=tl*u
    if under:
        uy=under*u; extra+=f'<path d="M{x0+.1*u:.0f} {uy:.0f} C{(x0+x1)/2:.0f} {uy+.06*u:.0f} {x1-.4*u:.0f} {uy-.04*u:.0f} {x1:.0f} {uy-.12*u:.0f}" fill="none" stroke="{fg}" stroke-width="{sw*u*.8:.1f}" stroke-linecap="round"/>'
    p=pad*u; vb=f'{x0-p:.0f} {y0-p:.0f} {x1-x0+2*p:.0f} {y1-y0+2*p:.0f}'
    return vb,f'<path d="{r["d"]}" fill="{fg}"/>{fl}{extra}'
def avatar(ff,fg,flame,fh,gap,slant,sw):
    return mark(ff,'ı',fg,flame,fh,gap,slant,sw,pad=.25)
V=[
 dict(n='L1. Чиста лінія',t='Тонкий рукописний напис, ніби виведений олівцем. Вогник намальований однією петлею, без заливки — продовження тієї ж лінії.',f='Sacramento',kw=dict(flame='loop',fh=.26,gap=.05,slant=.22,sw=.022)),
 dict(n='L2. Нитка',t='Лінія входить у напис зліва і виходить справа — як нитка, яку тягнуть через слова. Вогник заповнений бурштином.',f='Sacramento',kw=dict(flame='fill',fh=.24,gap=.05,slant=.22,sw=.022,lead=(-.02,.9),tail=(-.02,.9))),
 dict(n='L3. Вогник у вогнику',t='Контур вогника тим самим чорнилом, усередині — маленьке бурштинове полумʼя. Як свічка у прозорому гелі.',f='MsMadi',kw=dict(flame='double',fh=.36,gap=.06,slant=.2,sw=.028)),
 dict(n='L4. Висока і тонка',t='Вузький високий почерк — виглядає дорожче і тихіше. Вогник маленький, як крапка над «і».',f='Licorice',kw=dict(flame='fill',fh=.22,gap=.06,slant=.1,sw=.02)),
 dict(n='L5. Підпис',t='Як підпис майстра: легкий нахил і розчерк під словами, що закінчується вгорі. Найбільш «авторський» варіант.',f='Corinthia',kw=dict(flame='loop',fh=.3,gap=.05,slant=.22,sw=.02,under=.16)),
]
CSS='''body{margin:0;background:#E9E5DF;font-family:Manrope,sans-serif;width:1600px}
h1{font:500 15px Manrope;letter-spacing:.3em;text-transform:uppercase;color:#8b847b;margin:40px 60px 10px}
.row{display:grid;grid-template-columns:210px 520px 520px 190px;gap:16px;align-items:center;padding:16px 60px}
.lab{font-size:15px;color:#4a453f;line-height:1.5}.lab b{display:block;font-size:21px;color:#171412;margin-bottom:6px}
.pan{height:270px;border-radius:14px;display:flex;align-items:center;justify-content:center}
.light{background:#F3EDE4}.dark{background:#171412}.av{width:180px;height:180px;border-radius:50%;display:grid;place-items:center}
'''
rows=''
for v in V:
    ff=f'{D}/f/{v["f"]}.ttf'; k=v['kw']
    vb,b=mark(ff,'tepla svıchka',INK,**k); vb2,b2=mark(ff,'tepla svıchka',CREAM,**k)
    ak={x:k[x] for x in ('flame','fh','gap','slant','sw')}
    avb,ab=avatar(ff,CREAM,**ak)
    rows+=f'''<div class="row"><div class="lab"><b>{v["n"]}</b>{v["t"]}<br><span style="opacity:.6;font-size:12px">шрифт {v["f"]}</span></div>
<div class="pan light"><svg viewBox="{vb}" width="440" height="200" preserveAspectRatio="xMidYMid meet">{b}</svg></div>
<div class="pan dark"><svg viewBox="{vb2}" width="440" height="200" preserveAspectRatio="xMidYMid meet">{b2}</svg></div>
<div class="av dark"><svg viewBox="{avb}" width="110" height="120">{ab}</svg></div></div>'''
    open(f'{D}/{v["n"][:2]}-light.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">{b}</svg>')
open(D+'/board.html','w').write(f'<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;600&display=swap" rel="stylesheet"><style>{CSS}</style></head><body><h1>Tepla Svichka · одна лінія, вогник над «і»</h1>{rows}<div style="height:30px"></div></body></html>')
print('ok')
