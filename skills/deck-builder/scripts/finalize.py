"""Assemble the delivery from rendered pages: a PDF, numbered slide PNGs, an icon inventory,
the build sheet and exhibit data workbook (so every exhibit can be rebuilt in think-cell or
native Excel) and, when the user supplied reference images, side-by-side comparisons.

python3 finalize.py --out out --order order.txt --name "Deck Name" --dest final [--refs refs.json]

order.txt lists the page names in deck order (one per line or space separated).
It runs `preflight.py final` first and writes nothing while a fault remains. A revision gets a new name (v2, v3), and the
version before it moves to its own subfolder.
refs.json (optional) maps a page name to 1 or 2 reference image paths supplied by the user.
"""
import argparse
import json
import os
import re
import shutil
import sys
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import preflight                          # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument('--out', default='out')
ap.add_argument('--order', default='order.txt')
ap.add_argument('--name', required=True)
ap.add_argument('--dest', default='final')
ap.add_argument('--refs')
ap.add_argument('--work', default='work.json')
a = ap.parse_args()

names = open(a.order, encoding='utf-8').read().split()
if not os.path.exists(a.work):
    raise SystemExit(f'STOP. {a.work} is missing: the thinking behind this pack was never written down')
work = preflight.load(a.work)
bad = preflight.final_faults(work, a.out)
if [p['name'] for p in work['pages']] != names:
    bad.append(f"order: {a.order} and the pages in {a.work} are not the same list")
if bad:
    raise SystemExit('STOP. Nothing was written. Correct these first:\n' + '\n'.join(bad))

# Never delete the destination: it may be a folder the user named. An earlier version moves to its own subfolder.
os.makedirs(a.dest, exist_ok=True)
base, OURS = re.sub(r' v\d+$', '', a.name), ('Slides', 'Comparisons', 'Icon Inventory.md', 'Build Sheet.md', 'Exhibit Data.xlsx')
old = sorted((f for f in os.listdir(a.dest) if re.fullmatch(re.escape(base) + r'( v\d+)?\.pdf', f)),
             key=lambda f: int((re.search(r' v(\d+)\.pdf$', f) or [0, 1])[1]))
if old:
    k = int((re.search(r' v(\d+)\.pdf$', old[-1]) or [0, 1])[1])
    a.name, sub = f'{base} v{k + 1}', os.path.join(a.dest, f'Version {k}')
    os.makedirs(sub, exist_ok=True)
    for f in [old[-1], *OURS]:
        if os.path.exists(os.path.join(a.dest, f)):
            shutil.move(os.path.join(a.dest, f), os.path.join(sub, f))
os.makedirs(os.path.join(a.dest, 'Slides'), exist_ok=True)
ims = []
for k, n in enumerate(names):
    im = Image.open(os.path.join(a.out, f'{n}.png')).convert('RGB')
    im.save(os.path.join(a.dest, 'Slides', f'Slide {k + 1:02d}.png'))
    ims.append(im)
ims[0].save(os.path.join(a.dest, f'{a.name}.pdf'), save_all=True, append_images=ims[1:], resolution=200)

icf = os.path.join(a.out, 'icons.json')
ic = json.load(open(icf, encoding='utf-8')) if os.path.exists(icf) else {}
rows = [f'# {a.name} | Icon Inventory', '', 'Line icons in the palette of the deck. Names ending in "drawn" and those listed in icons.md as drawn are not from the stock set.', '',
        '| Page | Icon | Label on the page | Object shown |', '|---|---|---|---|']
mean = {i['icon']: i for i in work.get('icons', [])}
for k, n in enumerate(names):
    for i, s in ic.get(n, []):
        rows.append(f"| {k + 1} | {i} ({s:g} px) | {mean.get(i, {}).get('label', '')} | {mean.get(i, {}).get('object', '')} |")
open(os.path.join(a.dest, 'Icon Inventory.md'), 'w', encoding='utf-8').write('\n'.join(rows) + '\n')

if a.refs:
    refs = json.load(open(a.refs, encoding='utf-8'))
    os.makedirs(os.path.join(a.dest, 'Comparisons'), exist_ok=True)
    for k, n in enumerate(names):
        if n not in refs:
            continue
        s = Image.open(os.path.join(a.out, f'{n}.png')).convert('RGB').resize((1200, 675))
        c = Image.new('RGB', (1820, 700), 'white')
        c.paste(s, (10, 12))
        for j, rp in enumerate(refs[n][:2]):
            c.paste(Image.open(rp).convert('RGB').resize((600, 338)), (1215, 12 + j * 338))
        c.save(os.path.join(a.dest, 'Comparisons', f'Compare {k + 1:02d}.png'))
exf = os.path.join(a.out, 'exhibits.json')
if os.path.exists(exf):
    from openpyxl import Workbook
    from openpyxl.styles import Font
    ex = json.load(open(exf, encoding='utf-8'))
    pos = {n: k + 1 for k, n in enumerate(names)}
    ex = sorted([e for e in ex if e['page'] in pos], key=lambda e: pos[e['page']])
    md = [f'# {a.name} | Build Sheet', '',
          'How to rebuild each exhibit as a native, editable chart. Data for every exhibit is in Exhibit Data.xlsx, 1 sheet per exhibit.', '']
    wb = Workbook()
    wb.remove(wb.active)
    for i, e in enumerate(ex, 1):
        sheet = f"S{pos[e['page']]:02d} E{i:02d}"
        md += [f"## Slide {pos[e['page']]} | {e['title']}", f"- think-cell: {e['thinkcell']}", f"- Excel: {e['excel']}"]
        if e.get('compares'):
            md.append(f"- The reader compares: {e['compares']}")
        if e.get('shapes'):
            md.append(f"- PowerPoint shapes on top: {e['shapes']}")
        md.append(f"- Data: sheet {sheet}" + (f"; source {e['source']}" if e.get('source') else ''))
        rows = e['data']
        if rows:
            md += ['', '| ' + ' | '.join(map(str, rows[0])) + ' |', '|' + '---|' * len(rows[0])]
            md += ['| ' + ' | '.join(map(str, r)) + ' |' for r in rows[1:]]
        md.append('')
        ws = wb.create_sheet(sheet)
        ws['A1'] = f"Slide {pos[e['page']]} | {e['title']}"
        ws['A1'].font = Font(name='Arial', bold=True)
        for r, row in enumerate(rows, 3):
            for c, v in enumerate(row, 1):
                cell = ws.cell(row=r, column=c, value=v)
                cell.font = Font(name='Arial', bold=(r == 3))
        n = len(rows) + 4
        for label, val in (('think-cell', e['thinkcell']), ('Excel', e['excel']), ('Shapes', e.get('shapes', '')), ('Source', e.get('source', ''))):
            ws.cell(row=n, column=1, value=label).font = Font(name='Arial', bold=True)
            ws.cell(row=n, column=2, value=val).font = Font(name='Arial')
            n += 1
        ws.column_dimensions['A'].width = 28
    open(os.path.join(a.dest, 'Build Sheet.md'), 'w', encoding='utf-8').write('\n'.join(md) + '\n')
    if ex:
        wb.save(os.path.join(a.dest, 'Exhibit Data.xlsx'))
    missing = [n for n in names if n not in {e['page'] for e in ex}]
    print('pages with no recorded exhibit (cover, section break or close expected):', missing)
if work['paper'].get('attack', {}).get('by') != 'fresh reader':
    print('Say at delivery: No independent reader was used.')
if any(s.get('by') == 'builder, notes closed' for s in work.get('stranger', [])):
    print('Say at delivery: The builder did the stranger test alone.')
print('done', os.path.join(a.dest, a.name + '.pdf'))
