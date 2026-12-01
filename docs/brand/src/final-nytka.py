# Final files for the chosen variant: python3 final-nytka.py FONT_DIR OUT_DIR CODE
import sys, os, importlib.util
sp = importlib.util.spec_from_file_location('tp', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'thread-pro.py'))
tp = importlib.util.module_from_spec(sp); sp.loader.exec_module(tp)
FD, OUT, CODE = sys.argv[1], sys.argv[2], sys.argv[3]
code, name, font, kw, *_ = [v for v in tp.V if v[0] == CODE][0]
os.makedirs(OUT+'/svg', exist_ok=True)
vb, body = tp.build(FD, font, **kw); x, y, w, h = vb
def wm(fg, bg=None, pad=0):
    X, Y, Wd, Hd = x-pad*w, y-pad*w*.5, w*(1+2*pad), h+pad*w
    r = f'<rect x="{X:.0f}" y="{Y:.0f}" width="{Wd:.0f}" height="{Hd:.0f}" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{X:.0f} {Y:.0f} {Wd:.0f} {Hd:.0f}">{r}{body(fg)}</svg>'
F = {'wordmark-ink': wm(tp.INK), 'wordmark-cream': wm(tp.CREAM), 'wordmark-white': wm('#FFFFFF'), 'wordmark-black': wm('#000000'),
     'logo-on-light': wm(tp.INK, tp.CREAM, .08), 'logo-on-dark': wm(tp.CREAM, tp.INK, .08)}
av = tp.avatar(FD, font, **kw)
av = tp.avatar(FD, font, **kw)
F['avatar-dark'] = av(tp.INK, tp.CREAM); F['avatar-light'] = av(tp.CREAM, tp.INK)
for k, s in F.items(): open(f'{OUT}/svg/{k}.svg', 'w').write(s)
print(code, name)
