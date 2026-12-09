# Colour options for the flame / palette: python3 palettes.py FONT_DIR OUT_DIR [CODE]
import sys, os, importlib.util
sp = importlib.util.spec_from_file_location('tp', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'thread-pro.py'))
tp = importlib.util.module_from_spec(sp); sp.loader.exec_module(tp)
FD, OUT = sys.argv[1], sys.argv[2]; CODE = sys.argv[3] if len(sys.argv) > 3 else 'P3'
code, name, font, kw, *_ = [v for v in tp.V if v[0] == CODE][0]
GRAD = '<defs><linearGradient id="fg{i}" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#E2552F"/><stop offset=".55" stop-color="#F09A3A"/><stop offset="1" stop-color="#F7CF5C"/></linearGradient></defs>'
# (label, note, light bg, ink, dark bg, cream, flame)
P = [
 ('C1. Теракота', 'Цегляно-червоний, як жар. Тепло без «жовтизни». Мінус: на крафт-папері зливається.', '#F3EDE4', '#171412', '#171412', '#F3EDE4', '#C2502F'),
 ('C2. Справжнє полум\'я', 'Градієнт від жовтого до червоного — читається саме як вогонь. Мінус: у штампі/одним кольором градієнт втрачається, потрібна версія без нього.', '#FAF6EF', '#171412', '#171412', '#FAF6EF', 'GRAD'),
 ('C3. Бордо', 'Винний, дорогий, «вечірній». Мінус: на темному фоні слабо видно — вогник губиться.', '#F4EEE9', '#2A1A1C', '#2A1A1C', '#F4EEE9', '#9E2E3E'),
 ('C4. Мідь / рожеве золото', 'Мʼякий металевий відтінок, пасує до гелевого воску і скла. Мінус: на екрані може здатися блідим.', '#F5EFEA', '#2B2522', '#2B2522', '#F5EFEA', '#C47E5E'),
 ('C5. Пудра', 'Ніжний, жіночний, для подарункових наборів. Мінус: втрачається «вогонь» — читається як крапля.', '#F6EFEC', '#3A2E2E', '#3A2E2E', '#F6EFEC', '#D8938A'),
 ('C6. Ніч + корал', 'Темно-синій замість чорного, кораловий вогник. Найсвіжіша палітра. Мінус: синій — «холодний» для бренду «тепла».', '#F2F0EC', '#1B2433', '#1B2433', '#F2F0EC', '#EC7457'),
 ('C7. Шавлія', 'Сіро-зелена палітра, еко/натуральний настрій. Мінус: вогник зелений — нелогічно для свічки, працює лише як стиль.', '#F1F0EA', '#1F2620', '#1F2620', '#F1F0EA', '#8FA37E'),
 ('C8. Монохром', 'Вогник кольору напису. Найстриманіше, завжди друкується в 1 колір. Мінус: зникає єдиний акцент.', '#F3EDE4', '#171412', '#171412', '#F3EDE4', 'INK'),
]
vb, body = tp.build(FD, font, **kw); vbs = ' '.join(f'{v:.0f}' for v in vb); av = tp.avatar(FD, font, **kw)
def paint(svg, flame, ink, i):
    if flame == 'GRAD': return svg.replace(f'fill="{tp.AMB}"', f'fill="url(#fg{i})"').replace('>', '>'+GRAD.format(i=i), 1)
    return svg.replace(f'fill="{tp.AMB}"', f'fill="{ink if flame == "INK" else flame}"')
rows = ''; os.makedirs(OUT+'/svg', exist_ok=True); n = 0
for k, (lab, note, lb, ink, db, cr, fl) in enumerate(P):
    sw = '' if fl in ('GRAD', 'INK') else f'<span style="background:{fl}"></span>{fl}'
    if fl == 'GRAD': sw = '<span style="background:linear-gradient(#F7CF5C,#E2552F)"></span>градієнт'
    if fl == 'INK': sw = f'<span style="background:{ink}"></span>як напис'
    L = paint(f'<svg viewBox="{vbs}" width="430" height="150">{body(ink)}</svg>', fl, ink, n); n += 1
    D = paint(f'<svg viewBox="{vbs}" width="430" height="150">{body(cr)}</svg>', fl, cr, n); n += 1
    A = paint(av(db, cr, 150), fl, cr, n); n += 1
    A = A.replace('id="c"', f'id="c{k}"').replace('url(#c)', f'url(#c{k})')
    c = lab.split('.')[0]
    open(f'{OUT}/svg/{c}-light.svg', 'w').write(paint(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vbs}"><rect x="{vb[0]:.0f}" y="{vb[1]:.0f}" width="{vb[2]:.0f}" height="{vb[3]:.0f}" fill="{lb}"/>{body(ink)}</svg>', fl, ink, 0))
    open(f'{OUT}/svg/{c}-dark.svg', 'w').write(paint(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vbs}"><rect x="{vb[0]:.0f}" y="{vb[1]:.0f}" width="{vb[2]:.0f}" height="{vb[3]:.0f}" fill="{db}"/>{body(cr)}</svg>', fl, cr, 0))
    rows += (f'<div class="row"><div class="lab"><b>{lab}</b>{note}<div class="sw">{sw}</div></div>'
             f'<div class="pan" style="background:{lb}">{L}</div><div class="pan" style="background:{db}">{D}</div><div>{A}</div></div>')
CSS = '''@page{size:1600px 1660px;margin:0}body{margin:0;background:#E9E5DF;font-family:Manrope,sans-serif;width:1600px;padding-bottom:24px}
h1{font:600 15px Manrope;letter-spacing:.3em;text-transform:uppercase;color:#8b847b;margin:40px 60px 4px}.sub{margin:0 60px 10px;color:#6b645b;font-size:15px}
.row{display:grid;grid-template-columns:300px 460px 460px 160px;gap:16px;align-items:center;padding:8px 60px}
.lab{font-size:13.5px;color:#4a453f;line-height:1.45}.lab b{display:block;font-size:19px;color:#171412;margin-bottom:4px}
.sw{margin-top:6px;font-size:12.5px;color:#6b645b;display:flex;align-items:center;gap:8px}.sw span{width:18px;height:18px;border-radius:50%;display:inline-block}
.pan{height:178px;border-radius:12px;display:flex;align-items:center;justify-content:center}'''
open(f'{OUT}/board.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;600&display=swap" rel="stylesheet"><style>{CSS}</style></head><body><h1>Tepla Svichka · кольори вогника · {code} {name}</h1><div class="sub">Літери й нитка ті самі, змінюється вогник і (в C3–C7) відтінок фону та напису.</div>{rows}</body></html>')
print('ok')
