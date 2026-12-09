import sys,re; sys.path.insert(0,sys.argv[1]); D=sys.argv[1]
from shape import shape
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import RecordingPen
INK,CREAM,AMB='#171412','#F3EDE4','#D9933F'
FL='M10 1C13 7 17 11 17 18a7 7 0 0 1-14 0C3 12 7 8 10 1Z'
FF=f'{D}/f/Sacramento.ttf'; GS=TTFont(FF).getGlyphSet()
def pts(n):
    rp=RecordingPen(); GS[n].draw(rp); return [p for op,a in rp.value for p in a if p is not None]
def word(txt,dx=0):
    r=shape(FF,txt); G=r['glyphs']
    p=min(pts(G[0][1]),key=lambda q:q[0]); E=(dx+G[0][2]+p[0],-p[1])
    p=max(pts(G[-1][1]),key=lambda q:q[0]); X=(dx+G[-1][2]+p[0],-p[1])
    x0,y0,x1,y1=r['bbox']
    return dict(d=f'<path transform="translate({dx} 0)" d="{r["d"]}"/>',E=E,X=X,G=G,dx=dx,bbox=(x0+dx,y0,x1+dx,y1))
U=2048; SW=.022*U
def flame_for(w,fh=.24):
    ig=[g for g in w['G'] if g[1].startswith('dotless')][0]; tp=max(pts(ig[1]),key=lambda q:q[1])
    h=fh*U; s=h/30; fy=-tp[1]-.05*U-h; fx=w['dx']+ig[2]+tp[0]+.22*(.05*U+h/2)-10*s
    return f'<path d="{FL}" transform="translate({fx:.1f} {fy:.1f}) scale({s:.3f})" fill="{AMB}"/>'
class Pen:
    def __init__(s,x,y): s.x,s.y=x,y; s.d=f'M{x:.0f} {y:.0f}'
    def L(s,dx,dy): s.x+=dx*U; s.y+=dy*U; s.d+=f' L{s.x:.0f} {s.y:.0f}'
    def to(s,x,y): s.x,s.y=x,y; s.d+=f' L{x:.0f} {y:.0f}'
    def C(s,a,b,c,d_,e,f): 
        x,y=s.x,s.y; s.d+=f' C{x+a*U:.0f} {y+b*U:.0f} {x+c*U:.0f} {y+d_*U:.0f} {x+e*U:.0f} {y+f*U:.0f}'; s.x+=e*U; s.y+=f*U
    def beat(s,a=1.0):
        s.C(.03,-.09*a,.09,-.09*a,.12,0); s.L(.05,0); s.L(.03,.08*a); s.L(.06,-.78*a); s.peak=(s.x,s.y); s.L(.06,1.08*a); s.L(.04,-.38*a); s.L(.07,0)
        s.C(.04,-.15*a,.12,-.15*a,.16,0)
    def softbeat(s,a=1.0):
        s.C(.06,0,.06,-.1*a,.12,-.1*a); s.C(.06,0,.05,.12*a,.1,.12*a); s.C(.07,0,.05,-.7*a,.1,-.7*a); s.peak=(s.x,s.y); s.C(.06,0,.04,.95*a,.12,.95*a); s.C(.06,0,.06,-.37*a,.14,-.37*a)
    def heart(s,k=1.0):
        # з точки низу серця: ліва дуга, права дуга, назад донизу
        s.C(-.2*k,-.18*k,-.24*k,-.42*k,-.1*k,-.48*k); s.C(.07*k,-.03*k,.1*k,.04*k,.1*k,.1*k)
        s.C(0,-.06*k,.03*k,-.13*k,.1*k,-.1*k); s.C(.14*k,.06*k,.1*k,.3*k,-.1*k,.48*k)
def lineTo(p,x): p.to(x,p.y)
V=[]
# C1
w=word('tepla svıchka'); p=Pen(w['E'][0]-1.6*U,w['E'][1]); p.L(.55,0); p.beat(); lineTo(p,w['E'][0])
q=Pen(*w['X']); q.L(.8,0)
V.append(('C1. Один удар','Рівна нитка, один удар пульсу — і вона стає літерою «t». Найчитабельніший.',[w],p.d+' '+q.d,(w['E'][0]-1.15*U,w['G'][1][2]+.3*U)))
# C2
w=word('tepla svıchka'); p=Pen(w['E'][0]-2.0*U,w['E'][1]); p.L(.35,0); p.beat(.9); p.L(.18,0); p.heart(1.0); lineTo(p,w['E'][0])
q=Pen(*w['X']); q.L(.8,0)
V.append(('C2. Пульс і серце','Після удару пульсу нитка малює серце — привʼязка до варіанта 7 з серцем.',[w],p.d+' '+q.d,(w['E'][0]-1.35*U,w['E'][0]+.1*U)))
# C3
w=word('tepla svıchka'); p=Pen(w['E'][0]-1.6*U,w['E'][1]); p.L(.55,0); p.beat(); lineTo(p,w['E'][0])
q=Pen(*w['X']); q.L(.25,0); q.beat(.8); q.L(.5,0)
V.append(('C3. Пульс з двох боків','Нитка входить з ударом і виходить з ударом — напис «живе» всередині ритму.',[w],p.d+' '+q.d,(w['E'][0]-1.15*U,w['G'][1][2]+.3*U)))
# C4 — удар між словами
w1=word('tepla'); w2=word('svıchka'); gap=1.05*U
w2=word('svıchka', w1['X'][0]+gap-w2['E'][0])
p=Pen(w1['E'][0]-1.0*U,w1['E'][1]); lineTo(p,w1['E'][0])
m=Pen(*w1['X']); m.L(.12,0); m.beat(.85); m.to(w2['E'][0],w2['E'][1])
q=Pen(*w2['X']); q.L(.8,0)
V.append(('C4. Пульс між словами','Удар серця замість пробілу: «tepla» — пульс — «svichka».',[w1,w2],p.d+' '+m.d+' '+q.d,(w1['X'][0]-.2*U,w2['E'][0]+.2*U)))
# C5 — мʼякий
w=word('tepla svıchka'); p=Pen(w['E'][0]-1.7*U,w['E'][1]); p.C(.25,0,.3,.06,.5,.03); p.softbeat(); p.C(.12,0,.2,.02,.32,0); lineTo(p,w['E'][0])
q=Pen(*w['X']); q.C(.3,0,.5,.05,.8,0)
V.append(('C5. Мʼякий пульс','Пульс без гострих кутів, як нитка, що лягла хвилею. Найтепліший і «ручний».',[w],p.d+' '+q.d,(w['E'][0]-1.25*U,w['G'][1][2]+.3*U)))
def build(fg,words,thread):
    fw=[x for x in words if any(g[1].startswith('dotless') for g in x['G'])][0]
    body=f'<g fill="{fg}">{"".join(x["d"] for x in words)}</g>{flame_for(fw)}<path d="{thread}" fill="none" stroke="{fg}" stroke-width="{SW:.0f}" stroke-linecap="round" stroke-linejoin="round"/>'
    nums=[float(n) for n in re.findall(r'-?\d+\.?\d*',thread)]
    xs,ys=nums[::2],nums[1::2]
    x0=min([x['bbox'][0] for x in words]+xs); x1=max([x['bbox'][2] for x in words]+xs)
    y0=min([x['bbox'][1] for x in words]+ys+[-1.0*U]); y1=max([x['bbox'][3] for x in words]+ys); pd=.12*U
    return f'{x0-pd:.0f} {y0-pd:.0f} {x1-x0+2*pd:.0f} {y1-y0+2*pd:.0f}',body
CSS='''body{margin:0;background:#E9E5DF;font-family:Manrope,sans-serif;width:1600px}
h1{font:500 15px Manrope;letter-spacing:.3em;text-transform:uppercase;color:#8b847b;margin:40px 60px 10px}
.row{display:grid;grid-template-columns:210px 520px 520px 190px;gap:16px;align-items:center;padding:16px 60px}
.lab{font-size:15px;color:#4a453f;line-height:1.5}.lab b{display:block;font-size:21px;color:#171412;margin-bottom:6px}
.pan{height:270px;border-radius:14px;display:flex;align-items:center;justify-content:center}
.light{background:#F3EDE4}.dark{background:#171412}.av{width:180px;height:180px;border-radius:50%;overflow:hidden}
'''
def icon(kind):
    p=Pen(0,0); p.L(.35,0)
    if kind=='soft': p.softbeat()
    else: p.beat()
    if kind=='heart': p.L(.12,0); p.heart(1.0)
    p.L(.35,0); w=p.x; fl=''
    if kind!='heart':
        h=.2*U; sc=h/30; px,py=p.peak; fl=f'<path d="{FL}" transform="translate({px-10*sc:.0f} {py-.06*U-h:.0f}) scale({sc:.3f})" fill="{AMB}"/>'
    return w,p.d,fl
KINDS=['beat','heart','beat','beat','soft']
rows=''
for vi,(n,t,words,thr,(ax0,ax1)) in enumerate(V):
    vb,b=build(INK,words,thr); vb2,b2=build(CREAM,words,thr)
    open(f'{D}/{n[:2]}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">{b}</svg>')
    iw,idp,ifl=icon(KINDS[vi]); side=max(iw,1.55*U)*1.22
    av=f'<svg viewBox="{iw/2-side/2:.0f} {-.4*U-side/2:.0f} {side:.0f} {side:.0f}" width="180" height="180"><path d="{idp}" fill="none" stroke="{CREAM}" stroke-width="{SW*1.4:.0f}" stroke-linecap="round" stroke-linejoin="round"/>{ifl}</svg>'
    rows+=f'''<div class="row"><div class="lab"><b>{n}</b>{t}</div>
<div class="pan light"><svg viewBox="{vb}" width="480" height="200">{b}</svg></div>
<div class="pan dark"><svg viewBox="{vb2}" width="480" height="200">{b2}</svg></div>
<div class="av dark">{av}</div></div>'''
open(D+'/board3.html','w').write(f'<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;600&display=swap" rel="stylesheet"><style>{CSS}</style></head><body><h1>Tepla Svichka · нитка-кардіограма</h1>{rows}<div style="height:30px"></div></body></html>')
print('ok')
