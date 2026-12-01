import sys; D=sys.argv[1]; sys.path.insert(0,D)
from shape import shape
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import RecordingPen
INK,CREAM,AMB='#171412','#F3EDE4','#D9933F'
FL='M10 1C13 7 17 11 17 18a7 7 0 0 1-14 0C3 12 7 8 10 1Z'
def mk(fontname, sw, gap=.6, slant=.2, fh=.24, fgap=.05, lead=1.3, tail=1.0, amp=.1):
    FF=f'{D}/f/{fontname}.ttf'; tt=TTFont(FF); GS=tt.getGlyphSet()
    def pts(n):
        rp=RecordingPen(); GS[n].draw(rp); return [p for op,a in rp.value for p in a if p is not None]
    def word(txt,dx=0):
        r=shape(FF,txt); G=r['glyphs']
        p=min(pts(G[0][1]),key=lambda q:q[0]); E=(dx+G[0][2]+p[0],-p[1])
        p=max(pts(G[-1][1]),key=lambda q:q[0]); X=(dx+G[-1][2]+p[0],-p[1])
        x0,y0,x1,y1=r['bbox']; return dict(d=r['d'],dx=dx,E=E,X=X,G=G,bb=(x0+dx,y0,x1+dx,y1),u=r['upm'])
    w1=word('tepla'); u=w1['u']; w2=word('svıchka'); w2=word('svıchka',w1['X'][0]+gap*u-w2['E'][0])
    S=sw*u
    # flame
    ig=[g for g in w2['G'] if g[1].startswith('dotless')][0]; tp=max(pts(ig[1]),key=lambda q:q[1])
    h=fh*u; s=h/30; fy=-tp[1]-fgap*u-h; fx=w2['dx']+ig[2]+tp[0]+slant*(fgap*u+h/2)-10*s
    flame=f'<path d="{FL}" transform="translate({fx:.1f} {fy:.1f}) scale({s:.3f})" fill="{AMB}"/>'
    # thread: lead wave -> E1 ; X1 -> E2 bridge ; X2 -> tail wave
    ex,ey=w1['E']; L=lead*u; a=amp*u
    lead_d=(f'M{ex-L:.0f} {ey+a*.3:.0f} C{ex-L*.8:.0f} {ey-a:.0f} {ex-L*.6:.0f} {ey-a:.0f} {ex-L*.45:.0f} {ey:.0f} '
            f'S{ex-L*.15:.0f} {ey+a*.6:.0f} {ex:.0f} {ey:.0f}')
    x1,y1=w1['X']; x2,y2=w2['E']; mx=(x1+x2)/2
    bridge=f'M{x1:.0f} {y1:.0f} C{x1+.25*u:.0f} {y1:.0f} {mx-.1*u:.0f} {max(y1,y2)+.06*u:.0f} {mx:.0f} {max(y1,y2)+.06*u:.0f} S{x2-.25*u:.0f} {y2:.0f} {x2:.0f} {y2:.0f}'
    tx,ty=w2['X']; T=tail*u
    tail_d=f'M{tx:.0f} {ty:.0f} C{tx+T*.3:.0f} {ty:.0f} {tx+T*.45:.0f} {ty+a:.0f} {tx+T*.65:.0f} {ty+a*.4:.0f} S{tx+T*.9:.0f} {ty-a*.6:.0f} {tx+T:.0f} {ty-a*.2:.0f}'
    thread=lead_d+' '+bridge+' '+tail_d
    X0=ex-L; X1=tx+T; Y0=min(w1['bb'][1],w2['bb'][1],fy); Y1=max(w1['bb'][3],w2['bb'][3])
    def body(fg):
        return (f'<g fill="{fg}"><path d="{w1["d"]}"/><path transform="translate({w2["dx"]:.0f} 0)" d="{w2["d"]}"/></g>{flame}'
                f'<path d="{thread}" fill="none" stroke="{fg}" stroke-width="{S:.1f}" stroke-linecap="round"/>')
    p=.1*u
    return f'{X0-p:.0f} {Y0-p:.0f} {X1-X0+2*p:.0f} {Y1-Y0+2*p:.0f}', body, (fx+10*s, fy, h, u, w2, ig, tp, S)
V=[('N1. Sacramento','Рівний тонкий почерк, найбільш «ниткова» лінія. Нитка продовжує риску «t».','Sacramento',dict(sw=.022)),
   ('N2. Ms Madi','Мʼякший, з природним нахилом, як справжній почерк ручкою.','MsMadi',dict(sw=.03)),
   ('N3. Corinthia','Витончений каліграфічний підпис, найелегантніший.','Corinthia',dict(sw=.022,fh=.26)),
   ('N4. Licorice','Високий вузький почерк, стриманий і сучасний.','Licorice',dict(sw=.024,slant=.1)),
   ('N5. Allison','Легкий швидкий підпис, найбільш живий і невимушений.','Allison',dict(sw=.02,fh=.22)),]
CSS='''body{margin:0;background:#E9E5DF;font-family:Manrope,sans-serif;width:1600px}
h1{font:500 15px Manrope;letter-spacing:.3em;text-transform:uppercase;color:#8b847b;margin:40px 60px 10px}
.row{display:grid;grid-template-columns:210px 520px 520px 190px;gap:16px;align-items:center;padding:16px 60px}
.lab{font-size:15px;color:#4a453f;line-height:1.5}.lab b{display:block;font-size:21px;color:#171412;margin-bottom:6px}
.pan{height:270px;border-radius:14px;display:flex;align-items:center;justify-content:center}
.light{background:#F3EDE4}.dark{background:#171412}.av{width:180px;height:180px;border-radius:50%;overflow:hidden}
'''
def avatar(fontname,kw):
    FF=f'{D}/f/{fontname}.ttf'; tt=TTFont(FF); GS=tt.getGlyphSet()
    r=shape(FF,'ı'); u=r['upm']; g=r['glyphs'][0]
    rp=RecordingPen(); GS[g[1]].draw(rp); P=[p for op,a in rp.value for p in a if p is not None]
    L=min(P,key=lambda q:q[0]); Rr=max(P,key=lambda q:q[0]); T=max(P,key=lambda q:q[1])
    ex,ey=L[0],-L[1]; xx,xy=Rr[0],-Rr[1]
    sl=kw.get('slant',.2); fh=kw.get('fh',.24)*1.25; h=fh*u; s=h/30; fy=-T[1]-.06*u-h; fx=T[0]+sl*(.06*u+h/2)-10*s
    a=.1*u; S=kw['sw']*u*1.5
    th=(f'M{ex-1.0*u:.0f} {ey+a*.4:.0f} C{ex-.75*u:.0f} {ey-a:.0f} {ex-.5*u:.0f} {ey-a:.0f} {ex-.35*u:.0f} {ey:.0f} S{ex-.1*u:.0f} {ey+a*.5:.0f} {ex:.0f} {ey:.0f} '
        f'M{xx:.0f} {xy:.0f} C{xx+.25*u:.0f} {xy:.0f} {xx+.35*u:.0f} {xy+a:.0f} {xx+.55*u:.0f} {xy+a*.3:.0f} S{xx+.85*u:.0f} {xy-a*.6:.0f} {xx+1.0*u:.0f} {xy-a*.2:.0f}')
    cx=(r['bbox'][0]+r['bbox'][2])/2; top=fy; bot=r['bbox'][3]; cy=(top+bot)/2; R=max(.85*u,(bot-top)*.75)
    return (f'<svg viewBox="{cx-R:.0f} {cy-R:.0f} {2*R:.0f} {2*R:.0f}" width="180" height="180"><g transform="scale(1)">'
            f'<path d="{r["d"]}" fill="{CREAM}" stroke="{CREAM}" stroke-width="{S*.5:.0f}"/>'
            f'<path d="{FL}" transform="translate({fx:.1f} {fy:.1f}) scale({s:.3f})" fill="{AMB}"/>'
            f'<path d="{th}" fill="none" stroke="{CREAM}" stroke-width="{S:.0f}" stroke-linecap="round"/></g></svg>')
rows=''
for n,t,f,kw in V:
    vb,body,(fcx,fy,h,u,w2,ig,tp,S)=mk(f,**kw)
    open(f'{D}/{n[:2]}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">{body(INK)}</svg>')
    av=avatar(f,kw)
    rows+=f'''<div class="row"><div class="lab"><b>{n}</b>{t}</div>
<div class="pan light"><svg viewBox="{vb}" width="490" height="210">{body(INK)}</svg></div>
<div class="pan dark"><svg viewBox="{vb}" width="490" height="210">{body(CREAM)}</svg></div>
<div class="av dark">{av}</div></div>'''
open(D+'/board5.html','w').write(f'<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;600&display=swap" rel="stylesheet"><style>{CSS}</style></head><body><h1>Tepla Svichka · гарні літери + нитка</h1>{rows}<div style="height:30px"></div></body></html>')
print('ok')
