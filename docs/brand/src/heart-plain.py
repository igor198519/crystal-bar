# Clean script wordmark (no thread) with heart-flame over the dotless i: python3 heart-plain.py FONT_DIR OUT_DIR
import sys, os, importlib.util
D0 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D0)
def load(n, f):
    sp = importlib.util.spec_from_file_location(n, os.path.join(D0, f)); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
tp = load('tp', 'thread-pro.py'); hf = load('hf', 'heart-flame.py')
from shape import shape
from fontTools.ttLib import TTFont
INK, CR, ACC, FL = tp.INK, tp.CREAM, hf.ACC, tp.FL
heart = hf.heart
def tongue(a, c, s=.74):
    return f'<g transform="translate(10 25) rotate({a}) scale({s}) translate(-10 -1)"><path d="{FL}" fill="{c}"/></g>'
def k1(fg, bg): return tongue(148, ACC) + tongue(212, fg)                     # two tongues, two-tone
def k2(fg, bg): return heart(10, 10.5, 19, ACC) + f'<g transform="translate(10 1.2) scale(.5) translate(-10 -1)"><path d="{FL}" fill="{ACC}"/></g>'
def k3(fg, bg):                                                               # heart whose right lobe rises into a flame tongue
    return hf.m2(fg, bg)
def k4(fg, bg): return tongue(148, ACC) + tongue(212, ACC) + f'<path d="M10 25L10 13" stroke="{bg}" stroke-width="1.1"/>'  # mono, split by a hairline
def k5(fg, bg):                                                               # line heart (ink) + terracotta flame from the cleft
    return (f'<path d="M10 24.2C3 18.6 .6 13 2.2 10C3.8 7 8 7.4 10 11.2C12 7.4 16.2 7 17.8 10C19.4 13 17 18.6 10 24.2Z" fill="none" stroke="{fg}" stroke-width="1.6" stroke-linejoin="round"/>'
            f'<g transform="translate(10 .6) scale(.52) translate(-10 -1)"><path d="{FL}" fill="{ACC}"/></g>')
K = [
 ('K1', 'Два язички', 'PinyonScript', 'Pinyon Script', k1, .44, .16, 'Розвиток варіанта 7: два язички — теракотовий і кольору напису — разом дають серце. Вогонь і серце читаються одночасно.',
  'Мінус: знак ширший за «і», нахилений не так, як шрифт, — виглядає трохи «наклеєним».'),
 ('K2', 'Серце з вогником', 'Allura', 'Allura', k2, .42, .14, 'Серце замість крапки, з виїмки росте вогник. Найпростіший і найзрозуміліший знак, серце читається навіть у 1 см.',
  'Мінус: найбільш очікуваний — схожі знаки є в багатьох свічкових брендах на Etsy.'),
 ('K3', 'Серце-полумʼя', 'Parisienne', 'Parisienne', k3, .44, .14, 'Одна фігура: ліва половина — кругле серце, права витягується в язичок вогню. Найоригінальніший знак, не повторює варіант 7.',
  'Мінус: асиметричний — частина людей побачить «криве серце» або листок, а не вогонь.'),
 ('K4', 'Два язички, один колір', 'GreatVibes', 'Great Vibes', k4, .46, .15, 'Як К1, але обидва язички теракотові, розділені тонкою щілиною. Знак цілісніший, серце читається краще.',
  'Мінус: на темному фоні щілина губиться; Great Vibes дуже впізнаваний шрифт.'),
 ('K5', 'Контур серця + вогник', 'Allura', 'Allura', k5, .44, .14, 'Серце намальоване лінією в колір напису — як продовження почерку, кольоровий лише вогник.',
  'Мінус: контур тонкий; на аватарці менше 100 px серце «сіріє».'),
]
def build(FD, font, fh, fgap, slant=.2, track=0):
    ff = f'{FD}/{font}.ttf'; u = TTFont(ff)['head'].unitsPerEm
    r = shape(ff, 'tepla svıchka', track)
    ig = [g for g in r['glyphs'] if g[1].startswith('dotless')][0]
    top = min((q for c in tp.contours(ff, ig[1], ig[2]) for q in c), key=lambda q: q[1])
    h = fh*u; s = h/25; fy = top[1]-fgap*u-h; fx = top[0]+slant*(fgap*u+h/2)-10*s
    x0, y0, x1, y1 = r['bbox']; y0 = min(y0, fy); p = .1*u
    vb = (x0-p, y0-p, x1-x0+2*p, y1-y0+2*p)
    return vb, (lambda fg, bg, mk: f'<path d="{r["d"]}" fill="{fg}"/><g transform="translate({fx:.1f} {fy:.1f}) scale({s:.3f})">{mk(fg, bg)}</g>'), u
def avatar(FD, font, fh, fgap, mk, slant=.2):
    ff = f'{FD}/{font}.ttf'; u = TTFont(ff)['head'].unitsPerEm; r = shape(ff, 'ı'); g = r['glyphs'][0]
    C = tp.contours(ff, g[1], g[2]); top = min((q for c in C for q in c), key=lambda q: q[1])
    h = fh*u*1.15; s = h/25; fy = top[1]-fgap*u-h; fx = top[0]+slant*(fgap*u+h/2)-10*s
    bot = max(q[1] for c in C for q in c); cx = (fx+10*s+(min(q[0] for c in C for q in c)+max(q[0] for c in C for q in c))/2)/2; cy = (fy+bot)/2; R = (bot-fy)*.8
    def svg(bg, fg, size=None, cid='c'):
        sz = f' width="{size}" height="{size}"' if size else ''
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{cx-R:.0f} {cy-R:.0f} {2*R:.0f} {2*R:.0f}"{sz}>'
                f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{R:.0f}" fill="{bg}"/><path d="{r["d"]}" fill="{fg}"/>'
                f'<g transform="translate({fx:.1f} {fy:.1f}) scale({s:.3f})">{mk(fg, bg)}</g></svg>')
    return svg
if __name__ == '__main__':
    FD, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT+'/svg', exist_ok=True); rows = ''
    for code, title, font, fname, mk, fh, fgap, plus, minus in K:
        vb, body, u = build(FD, font, fh, fgap); vbs = ' '.join(f'{v:.0f}' for v in vb)
        av = avatar(FD, font, fh, fgap, mk)
        L = f'<svg viewBox="{vbs}" width="420" height="200">{body(INK, CR, mk)}</svg>'
        Dk = f'<svg viewBox="{vbs}" width="420" height="200">{body(CR, INK, mk)}</svg>'
        rect = lambda c: f'<rect x="{vb[0]:.0f}" y="{vb[1]:.0f}" width="{vb[2]:.0f}" height="{vb[3]:.0f}" fill="{c}"/>'
        open(f'{OUT}/svg/{code}-light.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vbs}">{rect(CR)}{body(INK, CR, mk)}</svg>')
        open(f'{OUT}/svg/{code}-dark.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vbs}">{rect(INK)}{body(CR, INK, mk)}</svg>')
        open(f'{OUT}/svg/{code}-avatar.svg', 'w').write(av(INK, CR))
        rows += (f'<div class="row"><div class="lab"><b>{code}. {title}</b><em>шрифт {fname}</em>{plus}<i>{minus}</i></div>'
                 f'<div class="pan light">{L}</div><div class="pan dark">{Dk}</div>'
                 f'<div class="avs">{av(INK, CR, 170)}<div class="sm">{av(INK, CR, 110)}{av(INK, CR, 94)}</div>'
                 f'<span>малі — у реальному розмірі: 110 px і ≈25 мм</span>'
                 f'<div class="mini"><svg viewBox="{vbs}" width="150">{body(INK, CR, mk)}</svg><small>напис 4 см</small></div></div></div>')
    CSS = '''@page{size:1600px 1690px;margin:0}body{margin:0;background:#E9E5DF;font-family:Manrope,sans-serif;width:1600px;padding-bottom:20px}
h1{font:600 15px Manrope;letter-spacing:.3em;text-transform:uppercase;color:#8b847b;margin:40px 60px 4px}.sub{margin:0 60px 12px;color:#6b645b;font-size:15px}
.row{display:grid;grid-template-columns:260px 440px 440px 290px;gap:14px;align-items:center;padding:10px 60px}
.lab{font-size:13.5px;color:#4a453f;line-height:1.45}.lab b{display:block;font-size:19px;color:#171412}.lab em{display:block;font-style:normal;font-size:12.5px;color:#8b847b;margin-bottom:5px}
.lab i{display:block;margin-top:6px;font-style:normal;color:#8a4b2a}
.pan{height:270px;border-radius:14px;display:flex;align-items:center;justify-content:center}.light{background:#F3EDE4}.dark{background:#171412}
.avs{display:grid;grid-template-columns:170px 112px;gap:8px;align-items:center}.sm{display:flex;flex-direction:column;gap:6px;align-items:center}
.avs span{grid-column:1/3;font-size:11.5px;color:#8b847b}.mini{grid-column:1/3;display:flex;align-items:center;gap:10px;background:#F3EDE4;border-radius:8px;padding:4px 8px}.mini small{font-size:11px;color:#8b847b}'''
    open(f'{OUT}/board.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;600&display=swap" rel="stylesheet"><style>{CSS}</style></head><body><h1>Tepla Svichka · серце у вогнику, без нитки</h1><div class="sub">Чистий рукописний напис, знак над «і» збільшено, щоб серце читалося і в написі. Колір — теракота #C2502F.</div>{rows}</body></html>')
    print('ok')
