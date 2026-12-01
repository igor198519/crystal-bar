# Tepla Svichka — script lettering + tapered thread joined tangentially to the stroke ends.
# usage: python3 thread-pro.py FONT_DIR OUT_DIR
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shape import shape
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen

INK, CREAM, AMB = '#171412', '#F3EDE4', '#D9933F'
FL = 'M10 1C13 7 17 11 17 18a7 7 0 0 1-14 0C3 12 7 8 10 1Z'   # flame 20x~25 box, tip at (10,1)

class Flat(BasePen):
    def __init__(s, gs): super().__init__(gs); s.C = []; s.cur = None
    def _moveTo(s, p): s.C.append([p]); s.cur = p
    def _lineTo(s, p): s.C[-1].append(p); s.cur = p
    def _curveToOne(s, a, b, c):
        p0 = s.cur
        for i in range(1, 13):
            t = i/12; m = 1-t
            s.C[-1].append((m**3*p0[0]+3*m*m*t*a[0]+3*m*t*t*b[0]+t**3*c[0], m**3*p0[1]+3*m*m*t*a[1]+3*m*t*t*b[1]+t**3*c[1]))
        s.cur = c
    def _qCurveToOne(s, a, b):
        p0 = s.cur
        for i in range(1, 9):
            t = i/8; m = 1-t
            s.C[-1].append((m*m*p0[0]+2*m*t*a[0]+t*t*b[0], m*m*p0[1]+2*m*t*a[1]+t*t*b[1]))
        s.cur = b
    def _closePath(s): pass
    def _endPath(s): pass

def contours(ff, gname, dx):
    gs = TTFont(ff).getGlyphSet(); p = Flat(gs); gs[gname].draw(p)
    return [[(x+dx, -y) for x, y in c] for c in p.C if len(c) > 2]

def stroke_end(C, side, u, r=0.05):
    """tip of the stroke ending at extreme `side` ('L'/'R'); returns (point, outward unit dir)."""
    best = None
    for c in C:
        for i, q in enumerate(c):
            k = -q[0] if side == 'L' else q[0]
            if best is None or k > best[0]: best = (k, c, i)
    _, c, i = best; tip = c[i]; n = len(c); R = r*u
    def walk(step):
        j = i
        for _ in range(n):
            j = (j+step) % n
            if math.dist(c[j], tip) >= R: return c[j]
        return c[j]
    a, b = walk(1), walk(-1); m = ((a[0]+b[0])/2, (a[1]+b[1])/2)
    d = (tip[0]-m[0], tip[1]-m[1]); L = math.hypot(*d) or 1
    # stroke-centre of the terminal: pull the tip slightly back inside the stroke
    return (tip[0]-d[0]/L*.006*u, tip[1]-d[1]/L*.006*u), (d[0]/L, d[1]/L)

def norm(v): L = math.hypot(*v) or 1; return (v[0]/L, v[1]/L)

def ribbon(knots, steps=40, h=.45):
    """knots: [(P, travel-dir, width)] -> filled tapered polygon path."""
    Lp, Rp = [], []
    for (P0, T0, w0), (P1, T1, w1) in zip(knots, knots[1:]):
        T0, T1 = norm(T0), norm(T1); D = math.dist(P0, P1)*h
        c1 = (P0[0]+T0[0]*D, P0[1]+T0[1]*D); c2 = (P1[0]-T1[0]*D, P1[1]-T1[1]*D)
        for i in range(steps+1):
            if Lp and i == 0: continue
            t = i/steps; m = 1-t
            x = m**3*P0[0]+3*m*m*t*c1[0]+3*m*t*t*c2[0]+t**3*P1[0]
            y = m**3*P0[1]+3*m*m*t*c1[1]+3*m*t*t*c2[1]+t**3*P1[1]
            tx = 3*m*m*(c1[0]-P0[0])+6*m*t*(c2[0]-c1[0])+3*t*t*(P1[0]-c2[0])
            ty = 3*m*m*(c1[1]-P0[1])+6*m*t*(c2[1]-c1[1])+3*t*t*(P1[1]-c2[1])
            nx, ny = norm((-ty, tx)); s = t*t*(3-2*t); w = (w0+(w1-w0)*s)/2
            Lp.append((x+nx*w, y+ny*w)); Rp.append((x-nx*w, y-ny*w))
    pts = Lp+Rp[::-1]
    return 'M'+' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts)+'Z'

def build(FD, font, sw, gap=.42, lead=1.25, tail=1.0, amp=.09, fh=.24, fgap=.05, slant=.2, dip=.03, track=0, flat=1.0):
    ff = f'{FD}/{font}.ttf'; u = TTFont(ff)['head'].unitsPerEm; W = sw*u
    r1 = shape(ff, 'tepla', track); C1 = contours(ff, r1['glyphs'][0][1], r1['glyphs'][0][2])
    Ca = contours(ff, r1['glyphs'][-1][1], r1['glyphs'][-1][2])
    E1, e1 = stroke_end(C1, 'L', u); X1, x1 = stroke_end(Ca, 'R', u)
    r2 = shape(ff, 'svıchka', track); g0 = r2['glyphs'][0]
    E2, e2 = stroke_end(contours(ff, g0[1], g0[2]), 'L', u)
    dx = X1[0]+gap*u-E2[0]
    E2 = (E2[0]+dx, E2[1])
    gl = r2['glyphs'][-1]; X2, x2 = stroke_end(contours(ff, gl[1], gl[2]+dx), 'R', u)
    a = amp*u; base = max(X1[1], E2[1])
    lead_k = [((E1[0]-lead*u, E1[1]+a*.35), (1, -.25), 0),
              ((E1[0]-lead*u*.55, E1[1]-a*.55), (1, .05), W*.85),
              ((E1[0]-lead*u*.2, E1[1]+a*.25), (1, 0), W),
              (E1, (-e1[0], -e1[1]), W)]
    # one long, shallow arc: tangents leave/enter the strokes, flattened toward horizontal
    bo = norm((x1[0]+flat, x1[1])); bi = norm((-e2[0]+flat, -e2[1]))
    mid = ((X1[0]+E2[0])/2, max(X1[1], E2[1])+dip*u)
    bridge_k = [(X1, bo, W), (mid, (1, 0), W*.85), (E2, bi, W)]
    tail_k = [(X2, x2, W), ((X2[0]+tail*u*.45, X2[1]+a*.45), (1, 0), W*.85),
              ((X2[0]+tail*u, X2[1]-a*.35), (1, -.15), 0)]
    thread = ''.join(ribbon(k) for k in (lead_k, bridge_k, tail_k))
    # flame instead of the dot over ı
    ig = [g for g in r2['glyphs'] if g[1].startswith('dotless')][0]
    top = min((q for c in contours(ff, ig[1], ig[2]+dx) for q in c), key=lambda q: q[1])
    h = fh*u; s = h/25; fy = top[1]-fgap*u-h; fx = top[0]+slant*(fgap*u+h/2)-10*s
    flame = f'<path d="{FL}" transform="translate({fx:.1f} {fy:.1f}) scale({s:.3f})" fill="{AMB}"/>'
    x0 = E1[0]-lead*u; xe = X2[0]+tail*u
    y0 = min(r1['bbox'][1], r2['bbox'][1], fy); y1 = max(r1['bbox'][3], r2['bbox'][3])
    p = .08*u
    vb = (x0-p, y0-p, xe-x0+2*p, y1-y0+2*p)
    def body(fg):
        return (f'<g fill="{fg}"><path d="{r1["d"]}"/><path transform="translate({dx:.1f} 0)" d="{r2["d"]}"/>'
                f'<path d="{thread}"/></g>{flame}')
    return vb, body

def avatar(FD, font, sw, fh=.24, slant=.2, amp=.09, scale=1.6, **_):
    ff = f'{FD}/{font}.ttf'; u = TTFont(ff)['head'].unitsPerEm; W = sw*u*scale
    r = shape(ff, 'ı'); g = r['glyphs'][0]; C = contours(ff, g[1], g[2])
    E, e = stroke_end(C, 'L', u); X, x = stroke_end(C, 'R', u); a = amp*u
    k1 = [((E[0]-1.1*u, E[1]+a*.2), (1, -.2), W*.6), ((E[0]-.45*u, E[1]-a*.5), (1, 0), W), (E, (-e[0], -e[1]), W)]
    k2 = [(X, x, W), ((X[0]+.45*u, X[1]+a*.5), (1, 0), W), ((X[0]+1.1*u, X[1]-a*.2), (1, -.2), W*.6)]
    top = min((q for c in C for q in c), key=lambda q: q[1])
    h = fh*u*1.3; s = h/25; fy = top[1]-.06*u-h; fx = top[0]+slant*(.06*u+h/2)-10*s
    bot = max(q[1] for c in C for q in c); cx = (min(q[0] for c in C for q in c)+max(q[0] for c in C for q in c))/2
    cy = (fy+bot)/2; R = max(.8*u, (bot-fy)*.78)
    def svg(bg, fg, size=None):
        sz = f' width="{size}" height="{size}"' if size else ''
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{cx-R:.0f} {cy-R:.0f} {2*R:.0f} {2*R:.0f}"{sz}>'
                f'<defs><clipPath id="c"><circle cx="{cx:.0f}" cy="{cy:.0f}" r="{R:.0f}"/></clipPath></defs>'
                f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{R:.0f}" fill="{bg}"/><g clip-path="url(#c)" fill="{fg}">'
                f'<path d="{r["d"]}" stroke="{fg}" stroke-width="{W*.35:.0f}"/><path d="{ribbon(k1)}{ribbon(k2)}"/></g>'
                f'<path d="{FL}" transform="translate({fx:.1f} {fy:.1f}) scale({s:.3f})" fill="{AMB}"/></svg>')
    return svg

V = [
 ('P1', 'Pinyon Script', 'PinyonScript', dict(sw=.016, gap=.62),
  'Класична гравірувальна копперплейт-пропис. Найбільш «дорогий» вигляд, нитка тонка як волосяна лінія шрифту й читається як його продовження.',
  'Мінус: контраст тонких ліній — на дрібних етикетках (<25 мм) волосяні лінії і нитка майже зникають.'),
 ('P2', 'Great Vibes', 'GreatVibes', dict(sw=.018, gap=.6),
  'Найпопулярніший професійний скрипт: мʼякі петлі, щільний рисунок, добре тримає малі розміри.',
  'Мінус: дуже впізнаваний (весільні запрошення, салони краси) — бренд менш унікальний.'),
 ('P3', 'Parisienne', 'Parisienne', dict(sw=.02, gap=.62),
  'Округлий, теплий, з рівномірнішою товщиною. Найкраще звʼязується з ниткою: штрихи заходять і виходять майже горизонтально.',
  'Мінус: менше «шику», ближче до кафе/кондитерської, ніж до свічок преміум.'),
 ('P4', 'Lavishly Yours', 'LavishlyYours', dict(sw=.016, gap=.64),
  'Легкий, повітряний, майже монолінійний — нитка й літери однакової товщини, тому все виглядає однією лінією.',
  'Мінус: «е» і «р» вузькі, на телефоні в 1 см напис читається гірше за інші.'),
 ('P5', 'Imperial Script', 'ImperialScript', dict(sw=.014, gap=.6, fh=.22),
  'Витончена пропис з тонкими розчерками, найближча до ручної каліграфії пером.',
  'Мінус: найтонші волосяні лінії з усіх; на темному фоні й у друці потрібна якість не нижче офсету.'),
]

if __name__ == '__main__':
    FD, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
    CSS = '''@page{size:1600px 1730px;margin:0}body{margin:0;background:#E9E5DF;font-family:Manrope,sans-serif;width:1600px;padding-bottom:30px}
h1{font:600 15px Manrope;letter-spacing:.3em;text-transform:uppercase;color:#8b847b;margin:44px 60px 6px}
.sub{margin:0 60px 14px;color:#6b645b;font-size:15px}
.row{display:grid;grid-template-columns:250px 500px 500px 190px;gap:16px;align-items:center;padding:12px 60px}
.lab{font-size:13.5px;color:#4a453f;line-height:1.45}.lab b{display:block;font-size:20px;color:#171412;margin-bottom:5px}
.lab i{display:block;margin-top:6px;font-style:normal;color:#8a4b2a}
.pan{height:300px;border-radius:14px;display:flex;align-items:center;justify-content:center}
.light{background:#F3EDE4}.dark{background:#171412}'''
    rows = ''
    for code, name, font, kw, plus, minus in V:
        vb, body = build(FD, font, **kw); vbs = ' '.join(f'{v:.0f}' for v in vb)
        open(f'{OUT}/{code}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vbs}">{body(INK)}</svg>')
        av = avatar(FD, font, **kw)
        rows += (f'<div class="row"><div class="lab"><b>{code}. {name}</b>{plus}<i>{minus}</i></div>'
                 f'<div class="pan light"><svg viewBox="{vbs}" width="470" height="220">{body(INK)}</svg></div>'
                 f'<div class="pan dark"><svg viewBox="{vbs}" width="470" height="220">{body(CREAM)}</svg></div>'
                 f'<div>{av(INK, CREAM, 180)}</div></div>')
    html = (f'<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;600&display=swap" rel="stylesheet">'
            f'<style>{CSS}</style></head><body><h1>Tepla Svichka · професійні скрипти + нитка</h1>'
            f'<div class="sub">Нитка тоншає на кінцях і входить у штрих літери по його дотичній — без «вузликів» і зламів.</div>{rows}</body></html>')
    open(f'{OUT}/board.html', 'w').write(html); print('ok')
