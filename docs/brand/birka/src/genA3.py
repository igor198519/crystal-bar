import re,sys
S=sys.argv[1]; src=open('/home/user/crystal-bar/docs/brand/serce-bez-nytky-svg/K3-light.svg').read()
vb=re.search(r'viewBox="([^"]+)"',src).group(1)
inner=re.sub(r'<rect[^>]*/>','',src.split('>',1)[1].rsplit('</svg>',1)[0])
LOGO=f'<svg viewBox="{vb}" class="logo">{inner}</svg>'
INK,TER='#171412','#C2502F'
FONT='<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600&family=Cormorant+Garamond:ital,wght@1,500&display=swap" rel="stylesheet">'
W,H=50,50
def front():
    return f'''<div class="tag"><div class="hole"></div>
<div class="fr">{LOGO}<div class="sub">гелева свічка ручної роботи</div></div></div>'''
def back(mirror=True):
    return f'''<div class="tag"><div class="hole {'r' if mirror else ''}"></div>
<div class="bk {'r' if mirror else ''}">
<div class="ln"><span>назва</span><i></i></div>
<div class="ln"><span>вага</span><i></i><em>г</em></div>
<div class="ln"><span>горітиме</span><i></i><em>год</em></div>
<div class="ig"><svg viewBox="0 0 24 24"><rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="{TER}" stroke-width="2"/><circle cx="12" cy="12" r="4.2" fill="none" stroke="{TER}" stroke-width="2"/><circle cx="17.3" cy="6.7" r="1.2" fill="{TER}"/></svg>teplasvichka</div>
</div></div>'''
CSS=f'''@page{{margin:0}}*{{box-sizing:border-box}}body{{margin:0;font-family:Manrope,sans-serif;color:{INK}}}
.tag{{width:{W}mm;height:{H}mm;position:relative;overflow:hidden;background:#fff}}
.hole{{position:absolute;left:50%;top:4mm;width:4mm;height:4mm;margin-left:-2mm;border-radius:50%;border:.15mm solid #b9b2a8}}
.hole.r{{}}
.fr{{position:absolute;left:3mm;right:3mm;top:9mm;bottom:3mm;display:flex;flex-direction:column;justify-content:center;align-items:center}}
.logo{{width:42mm;height:auto;display:block}}
.sub{{font-size:5pt;letter-spacing:.14em;text-transform:uppercase;margin-top:2mm;color:#5d5650}}
.bk{{position:absolute;left:5mm;right:5mm;top:12mm;bottom:5mm;display:flex;flex-direction:column;justify-content:space-between}}
.bk.r{{}}
.ln{{display:flex;align-items:flex-end;font-size:7pt;gap:1.5mm;height:6mm}}
.ln span{{width:13mm;letter-spacing:.06em;color:#5d5650}}
.ln i{{flex:1;border-bottom:.2mm solid {INK};height:3.6mm}}
.ln em{{font-style:normal;font-size:6.8pt;color:#5d5650}}
.ig{{display:flex;align-items:center;justify-content:center;gap:1.2mm;font-size:7.6pt;margin-top:1mm;font-weight:600;letter-spacing:.02em;color:{TER}}}
.ig svg{{width:3.4mm;height:3.4mm}}
'''
# 1) одна бірка для друкарні: 2 сторінки 54x34 з вильотом 2 мм
B=2
single=f'''<!doctype html><html><head><meta charset="utf-8">{FONT}<style>{CSS}
@page{{size:{W+2*B}mm {H+2*B}mm}}.pg{{width:{W+2*B}mm;height:{H+2*B}mm;padding:{B}mm;background:#fff;page-break-after:always;position:relative}}
.pg .tag{{overflow:visible}}</style></head><body>
<div class="pg">{front()}</div><div class="pg">{back(True)}</div></body></html>'''
open(S+'/single.html','w').write(single)
# 2) аркуш А4 3x9, лицьова і зворот (дзеркально для двостороннього друку)
cols,rows=3,5; gx,gy=6,0
GW=cols*W+(cols-1)*gx; GH=rows*H+(rows-1)*gy; ox=(210-GW)/2; oy=(297-GH)/2
def sheet(cell, mirror):
    cells=''
    for r in range(rows):
        for c in range(cols):
            cc=cols-1-c if mirror else c
            x=ox+cc*(W+gx); y=oy+r*(H+gy)
            cells+=f'<div style="position:absolute;left:{x}mm;top:{y}mm">{cell()}</div>'
    marks=''
    xs=sorted({ox+c*(W+gx) for c in range(cols)}|{ox+c*(W+gx)+W for c in range(cols)})
    ys=[oy+r*H for r in range(rows+1)]
    for x in xs:
        marks+=f'<div class="vm" style="left:{x}mm;top:{oy-6}mm"></div><div class="vm" style="left:{x}mm;top:{oy+GH+1}mm"></div>'
    for y in ys:
        marks+=f'<div class="hm" style="top:{y}mm;left:{ox-6}mm"></div><div class="hm" style="top:{y}mm;left:{ox+GW+1}mm"></div>'
    return f'<div class="a4">{cells}{marks}</div>'
a4=f'''<!doctype html><html><head><meta charset="utf-8">{FONT}<style>{CSS}
@page{{size:210mm 297mm}}.a4{{width:210mm;height:297mm;position:relative;page-break-after:always}}
.vm{{position:absolute;width:0;height:5mm;border-left:.15mm solid #000}}.hm{{position:absolute;height:0;width:5mm;border-top:.15mm solid #000}}
.a4 .tag{{outline:.1mm dashed #ddd}}
.note{{position:absolute;left:{ox}mm;top:4mm;font-size:6.5pt;color:#888}}</style></head><body>
{sheet(front,False).replace('<div class="a4">','<div class="a4"><div class="note">Лицьова сторона · А4 · масштаб 100% (без «підігнати») · 15 бірок 50×50 мм</div>',1)}
{sheet(lambda: back(True),True).replace('<div class="a4">','<div class="a4"><div class="note">Зворот · друкувати на звороті аркуша, переворот по довгому краю</div>',1)}
</body></html>'''
open(S+'/a4.html','w').write(a4)
# 3) превʼю
prev=f'''<!doctype html><html><head><meta charset="utf-8">{FONT}<style>{CSS}
body{{background:#E9E5DF;padding:30px;width:1000px}}.p{{display:flex;gap:40px;align-items:center}}
.z{{transform:scale(1);}}.cap{{font:500 14px Manrope;color:#8b847b;margin:8px 0 22px}}
.tag{{box-shadow:0 2px 10px rgba(0,0,0,.12);border-radius:1mm}}</style></head><body>
<div class="p"><div>{front()}<div class="cap">лицьова</div></div><div>{back(True)}<div class="cap">зворот</div></div></div></body></html>'''
open(S+'/prev.html','w').write(prev)
print(ox,oy,GW,GH)
# 4) файл для друкарні: обріз 50x30, виліт 2 мм, мітки різу, без кола-отвору
M=5  # поле від краю сторінки до лінії обрізу (виліт 2 + мітки)
PW,PH=W+2*M,H+2*M
def crop():
    m=''
    for x in (M,M+W):
        m+=f'<div class="v" style="left:{x}mm;top:0"></div><div class="v" style="left:{x}mm;top:{M+H+3}mm"></div>'
    for y in (M,M+H):
        m+=f'<div class="h" style="top:{y}mm;left:0"></div><div class="h" style="top:{y}mm;left:{M+W+3}mm"></div>'
    return m
pr=f'''<!doctype html><html><head><meta charset="utf-8">{FONT}<style>{CSS}
@page{{size:{PW}mm {PH}mm}}.pg{{width:{PW}mm;height:{PH}mm;position:relative;page-break-after:always;background:#fff}}
.pg .tag{{position:absolute;left:{M}mm;top:{M}mm;overflow:visible;background:transparent}}.hole{{display:none}}
.v{{position:absolute;width:0;height:2mm;border-left:.1mm solid #000}}.h{{position:absolute;height:0;width:2mm;border-top:.1mm solid #000}}
</style></head><body><div class="pg">{front()}{crop()}</div><div class="pg">{back(True)}{crop()}</div></body></html>'''
open(S+'/print.html','w').write(pr)
# 5) розкладка А3 під порізку: 5x7 = 35 бірок впритул (білий фон, спільні лінії різу)
PW3,PH3=297,420; cols,rows=5,7
GW,GH=cols*W,rows*H; ox,oy=(PW3-GW)/2,(PH3-GH)/2
def a3(cell,mirror,title):
    cells=''
    for r in range(rows):
        for c in range(cols):
            cc=cols-1-c if mirror else c
            cells+=f'<div class="tag" style="position:absolute;left:{ox+cc*W}mm;top:{oy+r*H}mm">{cell}</div>'
    m=''
    for i in range(cols+1):
        x=ox+i*W; m+=f'<div class="v" style="left:{x}mm;top:{oy-8}mm"></div><div class="v" style="left:{x}mm;top:{oy+GH+3}mm"></div>'
    for j in range(rows+1):
        y=oy+j*H; m+=f'<div class="h" style="top:{y}mm;left:{ox-8}mm"></div><div class="h" style="top:{y}mm;left:{ox+GW+3}mm"></div>'
    return f'<div class="pg"><div class="t">{title}</div>{cells}{m}</div>'
fi=front().split('<div class="tag">',1)[1].rsplit('</div>',1)[0]
bi=back(True).split('<div class="tag">',1)[1].rsplit('</div>',1)[0]
html=f'''<!doctype html><html><head><meta charset="utf-8">{FONT}<style>{CSS}
@page{{size:{PW3}mm {PH3}mm}}.pg{{width:{PW3}mm;height:{PH3}mm;position:relative;page-break-after:always;background:#fff}}
.hole{{display:none}}.tag{{background:transparent;overflow:visible}}
.v{{position:absolute;width:0;height:5mm;border-left:.1mm solid #000}}.h{{position:absolute;height:0;width:5mm;border-top:.1mm solid #000}}
.t{{position:absolute;left:{ox}mm;top:{oy-14}mm;font-size:6pt;color:#000}}</style></head><body>
{a3(fi,False,'Tepla Svichka · бірка 50×50 мм · 35 шт · ЛИЦЬОВА · A3 · 4+4 · переворот по довгому краю')}
{a3(bi,True,'Tepla Svichka · бірка 50×50 мм · 35 шт · ЗВОРОТ (дзеркально розкладено) · отвір Ø4 мм по центру, 6 мм від верху')}
</body></html>'''
open(S+'/a3.html','w').write(html)
