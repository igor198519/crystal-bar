import sys
D=sys.argv[1]
INK,CREAM,AMB='#171412','#F3EDE4','#D9933F'
FONTS='<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,300;0,9..144,500;1,9..144,300&family=Instrument+Serif:ital@0;1&family=Syne:wght@600&family=DM+Sans:opsz,wght@9..40,400;9..40,500&family=IBM+Plex+Mono:wght@400;500&family=Marcellus&family=Bodoni+Moda:opsz,wght@6..96,400;6..96,500&family=Archivo:wdth,wght@125,600&family=Italiana&family=Manrope:wght@500&display=swap" rel="stylesheet">'
CSS='''body{margin:0;background:#E9E5DF;font-family:Manrope,sans-serif;width:1600px}
h1{font:500 15px Manrope;letter-spacing:.3em;text-transform:uppercase;color:#8b847b;margin:40px 60px 10px}
.row{display:grid;grid-template-columns:210px 520px 520px 190px;gap:16px;align-items:center;padding:16px 60px}
.lab{font-size:15px;color:#4a453f;line-height:1.5}.lab b{display:block;font-size:21px;color:#171412;margin-bottom:6px}
.pan{height:270px;border-radius:14px;display:flex;align-items:center;justify-content:center;gap:22px;position:relative}
.col{flex-direction:column;gap:14px}.light{background:#F3EDE4;color:#171412}.dark{background:#171412;color:#F3EDE4}
.av{width:180px;height:180px;border-radius:50%;display:grid;place-items:center;overflow:hidden}
.rel{position:relative;display:inline-block}.rel>svg{position:absolute}
.note{margin:20px 60px;padding:28px 34px;background:#fff;border-radius:14px;font-size:16px;line-height:1.6;color:#2b2724}
.note h2{font:600 22px Manrope;margin:0 0 10px}.note table{border-collapse:collapse;width:100%;font-size:14.5px}.note td,.note th{border-bottom:1px solid #e4ddd2;padding:8px 10px;text-align:left;vertical-align:top}.note th{font-size:12px;text-transform:uppercase;letter-spacing:.1em;color:#8b847b}
'''
FL='M10 1C13 7 17 11 17 18a7 7 0 0 1-14 0C3 12 7 8 10 1Z'
HP='M50 88 C20 66 6 50 6 32 C6 18 17 8 30 8 C40 8 47 14 50 22 C53 14 60 8 70 8 C83 8 94 18 94 32 C94 50 80 66 50 88 Z'
def flame(x,y,s,fill,rot=0): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s}) translate(-10 -1)"><path d="{FL}" fill="{fill}"/></g>'
def heart(x,y,s,fill='none',stroke=None,sw=2.4,rot=0,extra=''):
    st=f' stroke="{stroke}" stroke-width="{sw}" vector-effect="non-scaling-stroke" stroke-linejoin="round"' if stroke else ''
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s}) translate(-50 -50)"><path d="{HP}" fill="{fill}"{st} {extra}/></g>'
def svg(vb,w,h,body,cls=''): return f'<svg viewBox="{vb}" width="{w}" height="{h}" class="{cls}">{body}</svg>'

# ---------- символи (fg = колір тексту/другого елемента) ----------
def m11(fg):  # два вогники-серце на одному ґноті, витонченіші
    return svg('0 0 100 112',84,94, flame(50,86,1.95,AMB,150)+flame(50,86,1.95,fg,210)+f'<line x1="50" y1="88" x2="50" y2="108" stroke="{fg}" stroke-width="2" stroke-linecap="round"/>')
def m12(fg):  # два переплетені контурні серця
    return svg('0 0 120 90',100,76, heart(44,46,.78,stroke=fg,sw=2.4)+heart(76,46,.78,stroke=AMB,sw=2.4))
def m13(fg):  # серце в серці: контур + бурштинове ядро
    return svg('0 0 100 100',84,84, heart(50,50,1,stroke=fg,sw=2.2)+heart(50,47,.36,fill=AMB))
def m14(fg):  # дві свічки, полумʼя — перевернуті серця
    b=f'<rect x="27" y="52" width="16" height="44" rx="3" fill="{fg}"/><rect x="57" y="40" width="16" height="56" rx="3" fill="{fg}"/>'
    b+=f'<line x1="35" y1="52" x2="35" y2="45" stroke="{fg}" stroke-width="1.6"/><line x1="65" y1="40" x2="65" y2="33" stroke="{fg}" stroke-width="1.6"/>'
    b+=heart(35,34,.2,fill=AMB,rot=180)+heart(65,22,.2,fill=AMB,rot=180)
    return svg('0 0 100 100',84,84,b)
def m15(fg):  # два серця з накладанням
    b=f'<defs><clipPath id="c15{fg[1:]}"><g transform="translate(64 50) scale(.72) translate(-50 -50)"><path d="{HP}"/></g></clipPath></defs>'
    b+=heart(40,50,.72,fill=AMB)+heart(64,50,.72,fill=fg)
    b+=f'<g clip-path="url(#c15{fg[1:]})">'+heart(40,50,.72,fill='#9a5f2a')+'</g>'
    return svg('0 0 104 90',96,84,b)
# інші
def m16(fg):  # печатка з круговим текстом
    t='TEPLA SVICHKA · HANDMADE CANDLES · '
    b=f'<defs><path id="cp{fg[1:]}" d="M60 60 m-44 0 a44 44 0 1 1 88 0 a44 44 0 1 1 -88 0"/></defs>'
    b+=f'<circle cx="60" cy="60" r="57" fill="none" stroke="{fg}" stroke-width="1.2"/><circle cx="60" cy="60" r="33" fill="none" stroke="{fg}" stroke-width=".8" opacity=".5"/>'
    b+=f'<text font-family="Syne" font-weight="600" font-size="8.6" letter-spacing="2.2" fill="{fg}"><textPath href="#cp{fg[1:]}">{t}</textPath></text>'+flame(60,40,1.55,AMB)
    return svg('0 0 120 120',150,150,b)
def m17(fg):  # арка-вікно з вогником
    b=f'<path d="M22 96 V44 a28 28 0 0 1 56 0 V96 Z" fill="none" stroke="{fg}" stroke-width="2.2"/>'+flame(50,46,1.6,AMB)+f'<line x1="50" y1="86" x2="50" y2="96" stroke="{fg}" stroke-width="2"/>'
    return svg('0 0 100 100',80,80,b)
def m20(fg):  # вогник однією лінією
    return svg('0 0 60 90',54,82,f'<path d="M30 4 C40 22 52 34 52 56 a22 22 0 0 1 -44 0 C8 40 18 30 24 22 C26 34 34 38 34 50 a6 6 0 0 1 -12 0" fill="none" stroke="{fg}" stroke-width="2.2" stroke-linecap="round"/><circle cx="28" cy="50" r="0"/>'+f'<path d="M28 44 c2 4 4 6 4 9 a4 4 0 0 1 -8 0 c0-3 2-5 4-9z" fill="{AMB}"/>')

def row(title,desc,lightf,darkf,avf,avbg):
    return f'''<div class="row"><div class="lab"><b>{title}</b>{desc}</div>
<div class="pan light{lightf[1]}">{lightf[0](INK)}</div><div class="pan dark{darkf[1]}">{darkf[0](CREAM)}</div>
<div class="av {'dark' if avbg=='d' else 'light'}">{avf(CREAM if avbg=='d' else INK)}</div></div>'''

def lk(mark, word, col=False):
    return (lambda fg: mark(fg)+word(fg), ' col' if col else '')
W=lambda style,txt: (lambda fg: f'<span style="{style}">{txt}</span>')
fr='font-family:Fraunces;font-weight:300;font-size:58px;letter-spacing:-.01em'
frc='font-family:Fraunces;font-weight:300;font-size:22px;letter-spacing:.5em;text-transform:uppercase;padding-left:.5em'
ins='font-family:\'Instrument Serif\';font-style:italic;font-size:64px'
dm='font-family:\'DM Sans\';font-weight:400;font-size:50px;letter-spacing:-.03em'

big=lambda m,s: (lambda fg: m(fg).replace(m(fg).split('width="')[1].split('"')[0],'',0))  # не використовується

def avatar(m,size):
    return lambda fg: m(fg).replace('width="','data-w="',1).replace('height="',f'width="{size}" height="',1)

rows_hearts=[
 row('11. Два вогники, один ґніт','Ваш варіант 7, але витонченіший: вужчі вогники й тонкий ґніт знизу — тепер це не просто серце, а свічка.',lk(m11,W(fr,'tepla svichka')),lk(m11,W(fr,'tepla svichka')),avatar(m11,104),'d'),
 row('12. Два переплетені серця','Тонкі контури, одне бурштинове. Символ «тепло двох людей» — для подарунків.',lk(m12,W(frc,'Tepla Svichka'),True),lk(m12,W(frc,'Tepla Svichka'),True),avatar(m12,120),'l'),
 row('13. Серце в серці','Контур серця, всередині маленьке бурштинове — як вогник у прозорій свічці.',lk(m13,W(ins,'Tepla Svichka')),lk(m13,W(ins,'Tepla Svichka')),avatar(m13,110),'d'),
 row('14. Дві свічки','Полумʼя — перевернуті серця: так вони стають схожими на вогник. Найбільш «свічковий» знак.',lk(m14,W(dm,'tepla svichka')),lk(m14,W(dm,'tepla svichka')),avatar(m14,118),'l'),
 row('15. Накладання','Два серця заходять одне на одне, на перетині — третій, темніший відтінок. Сучасний прийом без градієнтів.',lk(m15,W(frc,'Tepla Svichka'),True),lk(m15,W(frc,'Tepla Svichka'),True),avatar(m15,130),'d'),
]
def lw(fg):
    return f'<div style="text-align:center"><span style="font-family:Fraunces;font-weight:500;font-size:84px;letter-spacing:-.02em;line-height:1">tep<span class="rel">l<svg viewBox="0 0 20 30" width="16" height="24" style="left:50%;top:-14px;transform:translateX(-50%)"><path d="{FL}" fill="{AMB}"/></svg></span>a</span><div style="font-family:Fraunces;font-weight:300;font-size:17px;letter-spacing:.62em;padding-left:.62em;text-transform:uppercase;margin-top:12px">svichka</div></div>'
def label(fg):
    return f'<div style="border:1.5px solid {fg};padding:6px"><div style="border:1px solid {fg};padding:18px 34px;text-align:center"><div style="font-family:\'Bodoni Moda\';font-size:38px;letter-spacing:.18em">TEPLA SVICHKA</div><div style="font-family:\'IBM Plex Mono\';font-size:13px;letter-spacing:.12em;margin-top:8px;opacity:.75">№ 01 — HANDMADE CANDLE</div></div></div>'
rows_other=[
 row('16. Печатка','Круговий напис і вогник у центрі — як клеймо майстерні. Трендовий «ремісничий» формат, добре для наліпок.',(m16,''),(m16,''),avatar(m16,170),'d'),
 row('17. Арка','Арка-вікно з вогником і ґнотом — тренд «тиха розкіш» в інтерʼєрних брендах.',lk(m17,W(frc,'Tepla Svichka'),True),lk(m17,W(frc,'Tepla Svichka'),True),avatar(m17,110),'l'),
 row('18. Літера-свічка','Літера «l» стає свічкою з вогником. Знак прямо в назві, без окремої іконки.',(lw,''),(lw,''),(lambda fg:f'<span style="font-family:Fraunces;font-weight:500;font-size:110px;color:{fg}" class="rel">l<svg viewBox="0 0 20 30" width="22" height="33" style="left:50%;top:-14px;transform:translateX(-50%)"><path d="{FL}" fill="{AMB}"/></svg></span>'),'d'),
 row('19. Аптечна етикетка','Подвійна рамка, класичний шрифт і «№ 01» — як етикетки нішевої парфумерії (Le Labo, Diptyque).',(label,''),(label,''),(lambda fg:f'<div style="border:1.5px solid {fg};padding:4px;color:{fg}"><div style="border:1px solid {fg};padding:10px 14px;font-family:\'Bodoni Moda\';font-size:30px;letter-spacing:.1em">TS</div></div>'),'l'),
 row('20. Вогник однією лінією','Контур вогника однією лінією, всередині маленьке полумʼя. Ультрамінімалізм.',lk(m20,W(dm,'tepla svichka')),lk(m20,W(dm,'tepla svichka')),avatar(m20,90),'d'),
]
# ---------- Прометей ----------
def torch(fg):
    return svg('0 0 60 100',46,80,f'<path d="M22 46 H38 L33 96 H27 Z" fill="{fg}"/><rect x="19" y="40" width="22" height="6" rx="1.5" fill="{fg}"/>'+flame(30,4,1.65,AMB))
def meander(fg,w=360):
    def band(x0,x1):
        d=f'M{x0} 18 H{x1} '
        x=x0
        while x+14<=x1:
            d+=f'M{x} 18 V3 H{x+13} V13 H{x+5} V8 H{x+9} '
            x+=17
        return d
    return f'<svg width="{w}" height="22" viewBox="0 0 {w} 22"><path d="{band(1,w//2-22)}{band(w//2+22,w-1)}" fill="none" stroke="{fg}" stroke-width="1.3"/>{flame(w/2,1,.75,AMB)}</svg>'
def tword(fg, size=56):
    return f'<span style="font-family:Archivo;font-stretch:125%;font-weight:600;font-size:{size}px;letter-spacing:.06em;white-space:nowrap">PROME<span class="rel">T<svg viewBox="0 0 20 30" width="{size*.24}" height="{size*.36}" style="left:50%;top:-{size*.36}px;transform:translateX(-50%)"><path d="{FL}" fill="{AMB}"/></svg></span>EI</span>'
def pmono(fg):
    return f'<span class="rel" style="font-family:\'Bodoni Moda\';font-size:150px;line-height:1">P<svg viewBox="0 0 20 30" width="26" height="39" style="left:56%;top:20%"><path d="{FL}" fill="{AMB}"/></svg></span>'
rows_prom=[
 row('P1. Класика','Контрастний шрифт із засічками, тонкий вогник над «О». Відчуття старого європейського дому, як Cire Trudon.',
   (lambda fg:f'<div style="text-align:center"><span style="font-family:\'Bodoni Moda\';font-size:70px;letter-spacing:.12em">PR<span class="rel">O<svg viewBox="0 0 20 30" width="14" height="21" style="left:50%;top:-16px;transform:translateX(-50%)"><path d="{FL}" fill="{AMB}"/></svg></span>METEI</span><div style="font-family:Fraunces;font-size:14px;letter-spacing:.6em;margin-top:6px">HANDMADE CANDLES</div></div>',''),
   (lambda fg:f'<div style="text-align:center"><span style="font-family:\'Bodoni Moda\';font-size:70px;letter-spacing:.12em">PR<span class="rel">O<svg viewBox="0 0 20 30" width="14" height="21" style="left:50%;top:-16px;transform:translateX(-50%)"><path d="{FL}" fill="{AMB}"/></svg></span>METEI</span><div style="font-family:Fraunces;font-size:14px;letter-spacing:.6em;margin-top:6px">HANDMADE CANDLES</div></div>',''),
   (lambda fg:f'<span style="font-family:\'Bodoni Moda\';font-size:80px;color:{fg};margin-top:24px" class="rel">O<svg viewBox="0 0 20 30" width="16" height="24" style="left:50%;top:-14px;transform:translateX(-50%)"><path d="{FL}" fill="{AMB}"/></svg></span>'),'d'),
 row('P2. Монограма P','Велика «P» з вогником у петлі. Сильний знак для аватарки, печатки, сургучу.',
   (lambda fg: pmono(fg)+f'<span style="font-family:Marcellus;font-size:34px;letter-spacing:.3em">PROMETEI</span>',''),(lambda fg: pmono(fg)+f'<span style="font-family:Marcellus;font-size:34px;letter-spacing:.3em">PROMETEI</span>',''),
   (lambda fg: f'<div style="color:{fg};transform:scale(.8)">{pmono(fg)}</div>'),'d'),
 row('P3. Смолоскип','Прометей приніс людям вогонь — мінімальний смолоскип замість вогника. Сучасний широкий шрифт.',
   lk(torch,W('font-family:Archivo;font-stretch:125%;font-weight:600;font-size:46px;letter-spacing:.12em','PROMETEI')),lk(torch,W('font-family:Archivo;font-stretch:125%;font-weight:600;font-size:46px;letter-spacing:.12em','PROMETEI')),avatar(torch,96),'l'),
 row('P4. Меандр','Грецький орнамент тонкою лінією, у центрі — вогник. Натяк на міф без «музейності».',
   (lambda fg:f'<div style="text-align:center"><div style="font-family:Marcellus;font-size:62px;letter-spacing:.22em;padding-left:.22em">PROMETEI</div><div style="margin-top:10px">{meander(fg)}</div></div>',''),
   (lambda fg:f'<div style="text-align:center"><div style="font-family:Marcellus;font-size:62px;letter-spacing:.22em;padding-left:.22em">PROMETEI</div><div style="margin-top:10px">{meander(fg)}</div></div>',''),
   (lambda fg: f'<div style="text-align:center;color:{fg}"><div style="font-family:Marcellus;font-size:72px;line-height:1">P</div><div style="margin-top:8px">{meander(fg,120)}</div></div>'),'l'),
 row('P5. Літера-смолоскип','Буква «T» стає смолоскипом із вогником. Сміливий сучасний варіант.',(tword,''),(tword,''),(lambda fg:f'<span style="font-family:Archivo;font-stretch:125%;font-weight:600;font-size:84px;color:{fg};margin-top:30px" class="rel">T<svg viewBox="0 0 20 30" width="20" height="30" style="left:50%;top:-30px;transform:translateX(-50%)"><path d="{FL}" fill="{AMB}"/></svg></span>'),'d'),
]
research='''<div class="note"><h2>Як називаються і виглядають успішні бренди свічок</h2>
<table><tr><th>Бренд</th><th>Назва</th><th>Логотип</th></tr>
<tr><td>Diptyque (Париж, свічки з 1963)</td><td>Слово з мистецтва (диптих)</td><td>Овальна етикетка, рукописні літери — один впізнаваний знак роками</td></tr>
<tr><td>Cire Trudon (Франція)</td><td>Прізвище засновника + «віск»</td><td>Класичний шрифт із засічками, герб/емблема, історія як цінність</td></tr>
<tr><td>Byredo (Стокгольм)</td><td>Вигадане коротке слово</td><td>Тільки напис, великі літери, мінімалізм</td></tr>
<tr><td>Le Labo (Нью-Йорк)</td><td>«Лабораторія»</td><td>Друкарська машинка, аптечна етикетка</td></tr>
<tr><td>Boy Smells, P.F. Candle Co., Otherland (США)</td><td>Короткі, грайливі або імена</td><td>Прості написи без іконок, характер — у шрифті і пакуванні</td></tr>
<tr><td>Turbota candles, Wood Mood (Україна)</td><td>Слово-емоція або настрій</td><td>Простий напис, стиль тримається на продукті й фото</td></tr></table>
<p><b>Висновки:</b> 1) майже всі сильні бренди тримаються на <b>написі</b>, а не на іконці; знак — це печатка чи монограма для упаковки. 2) Іконки «серце», «вогник», «листочок» — типові для масового сегмента, у дорогих брендах їх майже немає. 3) Назва з історією (Прометей — вогонь, подарований людям) — сильніша за описову («тепла свічка»), але <b>Prometheus</b> як слово зайняте сотнями компаній; <b>Prometei</b> (офіційна транслітерація) — унікальніше і легше перевірити як торгову марку.</p></div>'''

def page(title, rows, extra=''):
    return f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body><h1>{title}</h1>{extra}{"".join(rows)}<div style="height:30px"></div></body></html>'
open(D+'/a.html','w').write(page('Tepla Svichka · 5 варіантів із двома серцями',rows_hearts))
open(D+'/b.html','w').write(page('Tepla Svichka · 5 інших варіантів',rows_other))
open(D+'/c.html','w').write(page('Prometei · огляд брендів і 5 варіантів',rows_prom,research))
print('ok')
