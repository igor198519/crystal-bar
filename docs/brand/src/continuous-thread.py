import sys,math; D=sys.argv[1]; sys.path.insert(0,D)
import line
INK,CREAM,AMB='#171412','#F3EDE4','#D9933F'
BASE=[p for p in line.T]
END=BASE[-1]; BASE=BASE[:-2]  # прибираємо прямий хвіст
def spiral(cx,cy,r0,turns,start_ang,outward=True,n=10):
    pts=[]
    for i in range(int(turns*n)+1):
        t=i/(turns*n); a=start_ang+2*math.pi*turns*t*(1 if outward else 1)
        r=r0*(t if outward else 1-t)+.02
        pts.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    return pts
V=[
 ('W1. Мʼяка хвиля','Нитка лягає легкою хвилею і переходить у риску «t». Весь логотип — одна лінія від початку до кінця.',
   [(-2.6,1.05),(-2.0,1.4),(-1.35,1.05),(-0.7,1.35),(-0.25,1.25)], [(11.6,0.05),(12.2,-0.12),(12.8,0.15),(13.4,0.02)]),
 ('W2. Вільна нитка','Більша амплітуда, ніби нитку тримають у руці і вона ще рухається.',
   [(-2.9,0.8),(-2.3,1.6),(-1.6,0.85),(-0.9,1.5),(-0.3,1.25)], [(11.6,0.05),(12.25,-0.3),(12.95,0.35),(13.6,0.0)]),
 ('W3. З петлею','Перед написом нитка робить одну петлю — як вузлик, з якого все починається.',
   [(-2.7,1.1),(-2.0,1.35),(-1.35,1.15),(-1.05,1.6),(-1.3,1.85),(-1.5,1.5),(-1.1,1.2),(-0.5,1.3),(-0.2,1.25)], [(11.6,0.05),(12.3,-0.1),(13.2,0.05)]),
 ('W4. Із клубка','Нитка розмотується з маленького клубка зліва і пише назву. Найбільш «ремісничий» сюжет.',
   'ball', [(11.6,0.05),(12.2,-0.1),(12.9,0.08),(13.3,0.0)]),
 ('W5. Нитка, що повертається','Нитка входить хвилею, пише назву і закінчується маленьким завитком — як нитка, що лишилась після шиття.',
   [(-2.6,1.05),(-2.0,1.4),(-1.35,1.05),(-0.7,1.35),(-0.25,1.25)], [(11.6,0.05),(12.1,-0.05),(12.5,0.25),(12.35,0.5),(12.1,0.35),(12.3,0.1),(12.8,0.02),(13.3,0.05)]),
]
SL=.22; SC=100
def build(lead,tail):
    if lead=='ball':
        sp=spiral(-1.9,1.0,.42,3.2,0)[::-1]  # з центру назовні -> розвернули: зовні до центру? хочемо: центр->назовні->нитка
        sp=spiral(-1.9,1.0,.42,3.2,0)
        lead=sp+[(-1.3,1.2),(-0.7,1.32),(-0.25,1.25)]
    T=lead+BASE+tail
    line.T=T; line.LEAD=T[0][0]
    P=[];corners=set()
    for k in T:
        if k=='c': corners.add(len(P)-1)
        else: P.append(k)
    C=line.catmull(P,corners,n=24)
    xy=[(x*SC+y*SC*SL,-y*SC) for x,y in C]
    d='M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in xy)
    # flame fill polygon
    fx=[(x,y) for x,y in xy if -y>122.5 and 690<x<800]
    fill='M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in fx)+'Z'
    xs=[p[0] for p in xy]; ys=[p[1] for p in xy]
    return d,fill,(min(xs),min(ys),max(xs),max(ys))
def svg(fg,d,fill,bb,w,h,pad=24,vb=None,sw=4.8):
    x0,y0,x1,y1=bb
    vb=vb or f'{x0-pad:.0f} {y0-pad:.0f} {x1-x0+2*pad:.0f} {y1-y0+2*pad:.0f}'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w}" height="{h}"><path d="{fill}" fill="{AMB}"/><path d="{d}" fill="none" stroke="{fg}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CSS='''body{margin:0;background:#E9E5DF;font-family:Manrope,sans-serif;width:1600px}
h1{font:500 15px Manrope;letter-spacing:.3em;text-transform:uppercase;color:#8b847b;margin:40px 60px 10px}
.row{display:grid;grid-template-columns:210px 520px 520px 190px;gap:16px;align-items:center;padding:16px 60px}
.lab{font-size:15px;color:#4a453f;line-height:1.5}.lab b{display:block;font-size:21px;color:#171412;margin-bottom:6px}
.pan{height:270px;border-radius:14px;display:flex;align-items:center;justify-content:center}
.light{background:#F3EDE4}.dark{background:#171412}.av{width:180px;height:180px;border-radius:50%;overflow:hidden}
'''
def avatar_path():
    sl=SL
    fl=[(0,1.22),'c',(-.15,1.42),(-.13,1.75),(0,2.08),'c',(.13,1.75),(.15,1.42),(0,1.22),'c']
    fl=[p if p=='c' else (p[0]-sl*(p[1]-1.0),p[1]) for p in fl]
    T=[(-1.5,.35),(-1.0,.6),(-.5,.35),(-.15,.6),(0,1.0)]+fl+[(0,1.0),(-.02,.4),(.02,.08),(.22,0),(.55,.3),(1.0,.1),(1.5,.35)]
    P=[];corners=set()
    for k in T:
        if k=='c': corners.add(len(P)-1)
        else: P.append(k)
    C=line.catmull(P,corners,n=24)
    xy=[(x*SC+y*SC*SL,-y*SC) for x,y in C]
    d='M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in xy)
    fx=[(x,y) for x,y in xy if -y>122.5 and -30<x<80]
    return d,'M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in fx)+'Z'
AD,AF=avatar_path()
rows=''
for n,t,lead,tail in V:
    d,fill,bb=build(lead,tail)
    open(f'{D}/{n[:2]}.svg','w').write(svg(INK,d,fill,bb,None,None).replace(' width="None" height="None"',''))
    av=svg(CREAM,AD,AF,(0,0,0,0),180,180,vb='-100 -245 280 280',sw=5)
    rows+=f'''<div class="row"><div class="lab"><b>{n}</b>{t}</div>
<div class="pan light">{svg(INK,d,fill,bb,490,210)}</div>
<div class="pan dark">{svg(CREAM,d,fill,bb,490,210)}</div>
<div class="av dark">{av}</div></div>'''
open(D+'/board4.html','w').write(f'<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;600&display=swap" rel="stylesheet"><style>{CSS}</style></head><body><h1>Tepla Svichka · одна суцільна нитка</h1>{rows}<div style="height:30px"></div></body></html>')
print('ok')
