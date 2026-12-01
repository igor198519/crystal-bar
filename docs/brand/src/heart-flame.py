# Heart-in-flame variants over the dotless i: python3 heart-flame.py FONT_DIR OUT_DIR
import sys, os, re, importlib.util
sp = importlib.util.spec_from_file_location('tp', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'thread-pro.py'))
tp = importlib.util.module_from_spec(sp); sp.loader.exec_module(tp)
ACC = '#C2502F'          # terracotta (amber rejected by the client)
FL = tp.FL
def heart(cx, top, w, fill):
    return (f'<path transform="translate({cx} {top}) scale({w})" fill="{fill}" d="M0 .25C-.05 .05-.5 0-.5 .3C-.5 .55-.2 .7 0 .92C.2 .7 .5 .55 .5 .3C.5 0 .05 .05 0 .25Z"/>')
# every mark lives in the flame box: 20 wide, tip at y≈1, base at y≈25
def m1(fg, bg):   # negative heart cut out of the flame
    return f'<path d="{FL}" fill="{ACC}"/>' + heart(10, 13.2, 9.2, bg)
def m2(fg, bg):   # heart whose right lobe rises into a flame tongue
    return (f'<path fill="{ACC}" d="M10 25C4.5 20.5 1 16.5 1.6 11.6C2.2 7.6 7 6.4 9.6 10.2'
            f'C10.2 6.4 12.4 3 15 .6C17 4.6 19.4 9 18.6 13.6C17.8 18.4 13.6 21.6 10 25Z"/>')
def m3(fg, bg):   # outline flame, solid heart inside
    return (f'<path d="{FL}" fill="none" stroke="{fg}" stroke-width="1.7" stroke-linejoin="round"/>' + heart(10, 13.4, 8.6, ACC))
def m4(fg, bg):   # two flame tongues meeting in a heart (as final variant 7)
    t = lambda a, c: f'<g transform="translate(10 25) rotate({a}) scale(.74) translate(-10 -1)"><path d="{FL}" fill="{c}"/></g>'
    return t(148, ACC) + t(212, fg)
def m5(fg, bg):   # heart as the dot, little flame rising from its cleft
    return (heart(10, 10.5, 19, ACC) +
            f'<g transform="translate(10 2.5) scale(.42) translate(-10 -1)"><path d="{FL}" fill="{ACC}"/></g>')
H = [
 ('H1', 'Негативне серце', 'P1', m1, 1.65, 'Класика: вогник із вирізаним серцем. Читається як вогонь, серце — «бонус».',
  'Мінус: в самому написі серце дрібне — читається, коли напис ширший за ~6 см; на фото чи крафті фон просвічує крізь серце.'),
 ('H2', 'Серце-полумʼя', 'P1', m2, 1.35, 'Одна фігура: ліва половина — серце, права витягується в язичок вогню. Найоригінальніший знак.',
  'Мінус: асиметричний — частина людей побачить лише «криве серце», а не вогонь.'),
 ('H3', 'Контур + серце', 'P1', m3, 1.7, 'Тонкий контур вогника в кольорі напису, всередині кольорове серце. Найлегший, найбільш «ювелірний».',
  'Мінус: контур тонкий — на аватарці 110 px і на наліпці тоншає майже до зникнення.'),
 ('H4', 'Два язички', 'P2', m4, 1.35, 'Два язички полумʼя разом утворюють серце — продовження раніше обраного варіанта 7.',
  'Мінус: над «і» знак широкий і перевернутий (вершина вниз), тому менше схожий на «крапку над і».'),
 ('H5', 'Серце з вогником', 'P2', m5, 1.4, 'Серце замість крапки, з виїмки росте маленький вогник. Серце читається першим за будь-якого розміру.',
  'Мінус: вогник маленький — у дрібному розмірі лишається просто серце, «свічка» губиться.'),
]
RX = re.compile(r'<path d="' + re.escape(FL) + r'" transform="translate\(([-\d.]+) ([-\d.]+)\) scale\(([-\d.]+)\)" fill="' + tp.AMB + '"/>')
def swap(svg, mark, k, fg, bg):
    def rep(m):
        x, y, s = map(float, m.groups()); S = s*k
        return f'<g transform="translate({x+10*s-10*S:.1f} {y+25*s-25*S:.1f}) scale({S:.3f})">{mark(fg, bg)}</g>'
    return RX.sub(rep, svg)
if __name__ == '__main__':
    FD, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT+'/svg', exist_ok=True)
    INK, CR = tp.INK, tp.CREAM; rows = ''; small = ''
    for code, title, fc, mark, k, plus, minus in H:
        _, fname, font, kw, *_ = [v for v in tp.V if v[0] == fc][0]
        vb, body = tp.build(FD, font, **kw); vbs = ' '.join(f'{v:.0f}' for v in vb); av = tp.avatar(FD, font, **kw)
        L = swap(f'<svg viewBox="{vbs}" width="420" height="180">{body(INK)}</svg>', mark, k, INK, CR)
        D = swap(f'<svg viewBox="{vbs}" width="420" height="180">{body(CR)}</svg>', mark, k, CR, INK)
        A = swap(av(INK, CR, 170), mark, k*1.35, CR, INK).replace('id="c"', f'id="c{code}"').replace('url(#c)', f'url(#c{code})')
        A110 = A.replace('width="170" height="170"', 'width="110" height="110"').replace(f'c{code}', f'd{code}')
        A94 = A.replace('width="170" height="170"', 'width="94" height="94"').replace(f'c{code}', f'e{code}')
        open(f'{OUT}/svg/{code}-light.svg', 'w').write(swap(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vbs}"><rect x="{vb[0]:.0f}" y="{vb[1]:.0f}" width="{vb[2]:.0f}" height="{vb[3]:.0f}" fill="{CR}"/>{body(INK)}</svg>', mark, k, INK, CR))
        open(f'{OUT}/svg/{code}-dark.svg', 'w').write(swap(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vbs}"><rect x="{vb[0]:.0f}" y="{vb[1]:.0f}" width="{vb[2]:.0f}" height="{vb[3]:.0f}" fill="{INK}"/>{body(CR)}</svg>', mark, k, CR, INK))
        open(f'{OUT}/svg/{code}-avatar.svg', 'w').write(swap(av(INK, CR), mark, k*1.35, CR, INK))
        rows += (f'<div class="row"><div class="lab"><b>{code}. {title}</b><em>{fc} {fname}</em>{plus}<i>{minus}</i></div>'
                 f'<div class="pan light">{L}</div><div class="pan dark">{D}</div>'
                 f'<div class="avs">{A}<div class="sm">{A110}{A94}</div><span>малі — у реальному розмірі: 110 px і ≈25 мм</span></div></div>')
    CSS = '''@page{size:1600px 1560px;margin:0}body{margin:0;background:#E9E5DF;font-family:Manrope,sans-serif;width:1600px;padding-bottom:20px}
h1{font:600 15px Manrope;letter-spacing:.3em;text-transform:uppercase;color:#8b847b;margin:40px 60px 4px}.sub{margin:0 60px 12px;color:#6b645b;font-size:15px}
.row{display:grid;grid-template-columns:260px 440px 440px 290px;gap:14px;align-items:center;padding:10px 60px}
.lab{font-size:13.5px;color:#4a453f;line-height:1.45}.lab b{display:block;font-size:19px;color:#171412}.lab em{display:block;font-style:normal;font-size:12.5px;color:#8b847b;margin-bottom:5px}
.lab i{display:block;margin-top:6px;font-style:normal;color:#8a4b2a}
.pan{height:270px;border-radius:14px;display:flex;align-items:center;justify-content:center}.light{background:#F3EDE4}.dark{background:#171412}
.avs{display:grid;grid-template-columns:170px 112px;gap:8px;align-items:center}.sm{display:flex;flex-direction:column;gap:6px;align-items:center}
.avs span{grid-column:1/3;font-size:11.5px;color:#8b847b}'''
    open(f'{OUT}/board.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;600&display=swap" rel="stylesheet"><style>{CSS}</style></head><body><h1>Tepla Svichka · серце у вогнику</h1><div class="sub">Композиція з ниткою як на дошці nytka-pro. Колір вогника — теракота #C2502F (замість бурштину). Праворуч — аватарка та перевірка в малому розмірі.</div>{rows}</body></html>')
    # real-size check page
    open(f'{OUT}/small.html', 'w').write('<body style="margin:20px;background:#ddd;display:flex;gap:30px">' + ''.join(
        f'<div>{swap(av(INK, CR, 110), m, k*1.35, CR, INK)}<br>{swap(av(INK, CR, 94), m, k*1.35, CR, INK)}</div>' for c, t, fc, m, k, *_ in H
        for av in [tp.avatar(FD, [v for v in tp.V if v[0] == fc][0][2], **[v for v in tp.V if v[0] == fc][0][3])]) + '</body>')
    print('ok')
