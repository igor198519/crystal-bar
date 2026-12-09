import sys; sys.path.insert(0,sys.argv[1]); D=sys.argv[1]
from shape import shape
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import RecordingPen
INK,CREAM,AMB='#171412','#F3EDE4','#D9933F'
FL='M10 1C13 7 17 11 17 18a7 7 0 0 1-14 0C3 12 7 8 10 1Z'
FF=f'{D}/f/Sacramento.ttf'; TT=TTFont(FF); GS=TT.getGlyphSet()
def pts(name):
    rp=RecordingPen(); GS[name].draw(rp); return [p for op,a in rp.value for p in a if p is not None]
r=shape(FF,'tepla svıchka'); u=r['upm']; G=r['glyphs']
# entry: leftmost point of first glyph; exit: rightmost of last
p=min(pts(G[0][1]),key=lambda q:q[0]); E=(G[0][2]+p[0],-p[1])
p=max(pts(G[-1][1]),key=lambda q:q[0]); X=(G[-1][2]+p[0],-p[1])
ig=[g for g in G if g[1].startswith('dotless')][0]; tp=max(pts(ig[1]),key=lambda q:q[1])
SW=.022*u
def flame(fh=.24):
    h=fh*u; s=h/30; fy=-tp[1]-.05*u-h; fx=ig[2]+tp[0]+.22*(.05*u+h/2)-10*s
    return f'<path d="{FL}" transform="translate({fx:.1f} {fy:.1f}) scale({s:.3f})" fill="{AMB}"/>',fy
def P(*xy): return ' '.join(f'{E[0]+a*u:.0f} {E[1]+b*u:.0f}' for a,b in zip(xy[::2],xy[1::2]))
def Q(*xy): return ' '.join(f'{X[0]+a*u:.0f} {X[1]+b*u:.0f}' for a,b in zip(xy[::2],xy[1::2]))
V=[
 ('T1. Пряма нитка','Нитка рівно тягнеться зліва і переходить у першу літеру. Найчистіший варіант.',
   f'M{P(-1.5,0)} L{P(0,0)}', ''),
 ('T2. Хвиля','Нитка лягає мʼякою хвилею, ніби її щойно витягнули з клубка.',
   f'M{P(-1.7,.12)} C{P(-1.25,.32, -.85,-.22, -.45,.02)} S{P(-.1,.01, 0,0)}', ''),
 ('T3. Петля','Перед входом у текст нитка робить одну петлю — як рух руки перед підписом.',
   f'M{P(-1.7,0)} C{P(-1.0,0, -.5,-.02, -.42,-.32)} C{P(-.36,-.62, -.78,-.62, -.72,-.32)} C{P(-.66,-.04, -.3,0, 0,0)}', ''),
 ('T4. Згори','Нитка спускається згори, ніби з котушки, і заходить у літеру знизу.',
   f'M{P(-.9,-1.15)} C{P(-.9,-.35, -.45,.03, 0,0)}', ''),
 ('T5. Крізь слова','Нитка входить зліва, проходить через напис і виходить справа, закінчуючись маленьким вузликом.',
   f'M{P(-1.3,0)} L{P(0,0)}', f'M{Q(0,0)} C{Q(.4,0, .75,.02, .9,-.12)} C{Q(1.0,-.24, .82,-.3, .8,-.16)} C{Q(.79,-.06, .95,.02, 1.25,0)}'),
]
def build(fg,lead,tail):
    fl,fy=flame(); x0,y0,x1,y1=r['bbox']
    body=f'<path d="{r["d"]}" fill="{fg}"/>{fl}<path d="{lead} {tail}" fill="none" stroke="{fg}" stroke-width="{SW:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
    import re
    nums=[float(n) for n in re.findall(r'-?\d+\.?\d*',lead+' '+tail)]
    xs,ys=nums[::2],nums[1::2]
    x0=min(x0,*xs); x1=max(x1,*xs); y0=min(y0,fy,*ys); y1=max(y1,*ys); p=.12*u
    return f'{x0-p:.0f} {y0-p:.0f} {x1-x0+2*p:.0f} {y1-y0+2*p:.0f}',body
CSS='''body{margin:0;background:#E9E5DF;font-family:Manrope,sans-serif;width:1600px}
h1{font:500 15px Manrope;letter-spacing:.3em;text-transform:uppercase;color:#8b847b;margin:40px 60px 10px}
.row{display:grid;grid-template-columns:210px 520px 520px 190px;gap:16px;align-items:center;padding:16px 60px}
.lab{font-size:15px;color:#4a453f;line-height:1.5}.lab b{display:block;font-size:21px;color:#171412;margin-bottom:6px}
.pan{height:270px;border-radius:14px;display:flex;align-items:center;justify-content:center}
.light{background:#F3EDE4}.dark{background:#171412}.av{width:180px;height:180px;border-radius:50%;display:grid;place-items:center;overflow:hidden}
'''
# avatar: «t» з ниткою (перша літера + вхід) — однаковий для всіх, різна нитка
rt=shape(FF,'t')
rows=''
for n,t,lead,tail in V:
    vb,b=build(INK,lead,tail); vb2,b2=build(CREAM,lead,tail)
    open(f'{D}/{n[:2]}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">{b}</svg>')
    ax0=E[0]-.75*u; ax1=G[1][2]+.25*u; ay0=-1.25*u; ay1=.75*u
    av=f'<svg viewBox="{ax0:.0f} {ay0:.0f} {ax1-ax0:.0f} {ay1-ay0:.0f}" width="180" height="180">{b2}</svg>'
    rows+=f'''<div class="row"><div class="lab"><b>{n}</b>{t}</div>
<div class="pan light"><svg viewBox="{vb}" width="470" height="200">{b}</svg></div>
<div class="pan dark"><svg viewBox="{vb2}" width="470" height="200">{b2}</svg></div>
<div class="av dark" style="display:flex;justify-content:center">{av}</div></div>'''
open(D+'/board2.html','w').write(f'<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;600&display=swap" rel="stylesheet"><style>{CSS}</style></head><body><h1>Tepla Svichka · нитка входить у текст</h1>{rows}<div style="height:30px"></div></body></html>')
print(E,X)
