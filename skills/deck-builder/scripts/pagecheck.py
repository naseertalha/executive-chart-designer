"""What the page looks like, measured: words against words, lines, bars and icons; gridlines; line charts that do not show
time; dark colour; empty areas; and the sameness of a pack. kit.py runs the page checks on every render, preflight.py
runs the rest. A clean result proves tidiness and variety only. It does not prove that a page is good."""
import os
import re
import statistics as st
from collections import Counter

JS = '''()=>{
 const o={words:[],icons:[],lines:[],bars:[],legend:[],dots:[]}; const z=[...document.querySelectorAll('svg *')];
 document.querySelectorAll('.t').forEach((e,n)=>{ if(e.id==='foot') return;
   const w=document.createTreeWalker(e,NodeFilter.SHOW_TEXT), solid=getComputedStyle(e).backgroundColor!=='rgba(0, 0, 0, 0)'; let k;
   while(k=w.nextNode()){ const r=document.createRange(); r.selectNodeContents(k);
     for(const q of r.getClientRects()) if(q.width>2)
       o.words.push([q.left,q.top+q.height*.18,q.right,q.bottom-q.height*.20,n,k.textContent.trim(),solid]); }});
 document.querySelectorAll('svg g[transform]').forEach(g=>{const q=g.getBoundingClientRect(); o.icons.push([q.left,q.top,q.right,q.bottom]);});
 document.querySelectorAll('svg path').forEach(p=>{ if(p.closest('g')||p.closest('defs')||p.getAttribute('fill')!=='none') return;
   if(/[ACQSTHV]/i.test(p.getAttribute('d'))){ if((p.getAttribute('stroke')||'none')==='none'||/z$/i.test(p.getAttribute('d').trim())) return;   // a curve: 24 short pieces
     const L=p.getTotalLength(); let a=p.getPointAtLength(0); for(let i=1;i<=24;i++){const b=p.getPointAtLength(L*i/24); o.lines.push([a.x,a.y,b.x,b.y,z.indexOf(p)]); a=b;} return; }
   const m=(p.getAttribute('d').match(/-?[0-9.]+/g)||[]).map(Number); for(let i=0;i+3<m.length;i+=2) o.lines.push([m[i],m[i+1],m[i+2],m[i+3],z.indexOf(p)]); });
 document.querySelectorAll('svg rect').forEach(r=>{ if(r.closest('defs')) return; const b=[+r.getAttribute('x'),+r.getAttribute('y'),+r.getAttribute('width'),+r.getAttribute('height')], c=r.getAttribute('fill');
   if(b[2]===12&&b[3]===12&&b[1]>790) o.legend.push(c); else if(b[2]>3&&b[3]>3) o.bars.push([b[0],b[1],b[0]+b[2],b[1]+b[3],z.indexOf(r)]); });
 document.querySelectorAll('svg circle').forEach(c=>{ if(c.closest('defs')||c.getAttribute('fill')==='none') return; const q=c.getBoundingClientRect(); o.dots.push([q.left,q.top,q.right,q.bottom,z.indexOf(c)]); });
 return o }'''
hit = lambda a, b, m=1: a[0] < b[2]-m and b[0] < a[2]-m and a[1] < b[3]-m and b[1] < a[3]-m
def crossed(t, l):
    return any(t[0]+2 < l[0]+(l[2]-l[0])*i/60 < t[2]-2 and t[1]+2 < l[1]+(l[3]-l[1])*i/60 < t[3]-2 for i in range(61))
def lab(h):
    c = [int(h[i:i+2], 16)/255 for i in (1, 3, 5)]; c = [v/12.92 if v <= .04045 else ((v+.055)/1.055)**2.4 for v in c]
    x, y, z = (sum(a*b for a, b in zip(r, c)) for r in ((.4124, .3576, .1805), (.2126, .7152, .0722), (.0193, .1192, .9505)))
    f = [v**(1/3) if v > .008856 else 7.787*v+16/116 for v in (x/.95047, y, z/1.08883)]
    return 116*f[1]-16, 500*(f[0]-f[1]), 200*(f[1]-f[2])
gap = lambda a, b: sum((p-q)**2 for p, q in zip(lab(a), lab(b)))**.5


def page_faults(o):
    """Collisions between what is really drawn. `o` is the result of JS on a rendered page."""
    r, w = [], o['words']
    for i, t in enumerate(w):
        r += [('text on text', t[5][:40], u[5][:40]) for u in w[i+1:] if t[4] != u[4] and hit(t, u)]
        r += [('text touches an icon', t[5][:40])] * any(hit(t, q, -4) for q in o['icons'])
        r += [('line through text', t[5][:40])] * (not t[6] and any(
            crossed(t, l) and not any(b[4] > l[4] and hit(t, b) for b in o['bars']) and not any(d[4] > l[4] and d[0]-2 <= t[0] and t[2] <= d[2]+2 and hit(t, d) for d in o['dots'])
            for l in o['lines']))
        for b in o['bars']:
            if b[2] - b[0] < 1590 and t[1] > b[1] and t[3] < b[3] and ((t[0] < b[0]-2 < t[2]-4) or (t[0]+4 < b[2]+2 < t[2])):
                r.append(('text over the edge of a bar', t[5][:40])); break
    return r

MONTHS = 'jan feb mar apr may jun jul aug sep oct nov dec'.split()

def is_time(v):
    t = str(v).strip().lower()
    if re.fullmatch(r'(fy|cy)?\s?(19|20)\d\d(e|f)?', t): return True                    # 2031, FY2031
    if re.fullmatch(r'\d\d-\d\d(-\d\d)?|\d{4}-\d\d(-\d\d)?|q[1-4].*|h[12].*|week \d+|month \d+|year \d+', t): return True
    return t in ('start', 'today') or t.startswith('end of') or any(re.search(rf'\b{m}', t) for m in MONTHS)

def line_charts(exhibits):
    out = []
    for e in exhibits:
        if not re.search(r'\bline\b', e['thinkcell'], re.I) or not re.match(r'line\b', e['excel'], re.I): continue
        first = [r[0] for r in e['data'][1:] if r and r[0] != '']
        head = e['data'][0][1:]
        if head and sum(map(is_time, head)) >= .8 * len(head): continue                        # time runs across the columns
        if first and sum(map(is_time, first)) < .8 * len(first):
            out.append(f"{e['page']}: '{e['title']}' is a line chart over '{e['data'][0][0]}', which is not time. Show 2 to 4 named cases as bars")
    return out

def gridlines(html):
    P = []
    for tag in re.findall(r'<path[^>]*>', html):
        m = re.search(r"d=['\"]M ?(-?[\d.]+)[ ,](-?[\d.]+) ?L ?(-?[\d.]+)[ ,](-?[\d.]+)['\"]", tag); w = re.search(r"stroke-width=['\"]([\d.]+)", tag)
        if m and w and float(w[1]) <= 2: P.append(tuple(map(float, m.groups())))          # thicker lines are bars
    T = [(float(x), float(y), t) for x, y, t in re.findall(r"left:(-?[\d.]+)px;top:(-?[\d.]+)px;[^>]*>([−-]?\d[\d.,]*%?)</div>", html)]
    h = [p for p in P if abs(p[1]-p[3]) < 1 and p[2]-p[0] > 150 and any(abs(y+12-p[1]) < 6 and 0 < p[0]-x < 90 for x, y, _ in T)]
    v = {}
    for p in P:
        if abs(p[0]-p[2]) < 1 and abs(p[3]-p[1]) > 120: v.setdefault((round(min(p[1], p[3])), round(max(p[1], p[3]))), set()).add(round(p[0]))
    n = max([len(s) for s in v.values()] or [0]); out = []
    if len(h) >= 3: out.append(f'{len(h)} horizontal gridlines beside axis numbers')
    if n >= 3: out.append(f'{n} vertical lines of the same length')
    return out

def light(h):
    if not re.fullmatch(r'#[0-9A-Fa-f]{6}', h or ''): return False
    c = [int(h[i:i+2], 16) for i in (1, 3, 5)]
    return min(c) > 225 and h.upper() != '#FFFFFF'
def rects(s):
    out = []
    for t in re.findall(r'<rect[^>]*>', s):
        a = dict(re.findall(r"([\w-]+)=['\"]([^'\"]*)['\"]", t))
        try: out.append((float(a['x']), float(a['y']), float(a['width']), float(a['height']), a.get('fill')))
        except (KeyError, ValueError): pass
    return out
def filled_rows(s):                                   # 2 or more pale bands of the same width, 1 below the other
    c = Counter((round(x), round(w)) for x, y, w, h, f in rects(s) if light(f) and w > 400 and 30 < h < 220)
    return any(n >= 2 for n in c.values())
def icon_list(s):                                     # 3 or more icons in 1 column or 1 row
    p = [(round(float(x)), round(float(y))) for x, y in re.findall(r"<g transform=['\"]translate\(([-\d.]+)[ ,]+([-\d.]+)\)", s)]
    return max([0] + [sum(abs(a[k]-b[k]) < 12 for b in p) for a in p for k in (0, 1)]) >= 3
def sub(s):
    m = re.search(r"top:80px;[^>]*>(.*?)</div>", s, re.S)
    return re.sub('<[^>]+>', '', m[1]).strip() if m else ''
def family(e):
    t = (e['thinkcell'] + ' ' + e['excel']).lower()
    for k, n in (('bubble', 'bubble'), ('scatter', 'scatter'), ('waterfall', 'waterfall'), ('mekko', 'mekko'), ('table', 'table'), ('line', 'line'), ('area', 'area'), ('bar', 'bar or column'), ('column', 'bar or column')):
        if k in t: return n
    return 'drawn'
def empty_share(png):                                 # empty cells in a grid of 12 by 6
    from PIL import Image
    im = Image.open(png).convert('L').resize((1200, 675)); bg = im.getpixel((3, 3)); n = 0
    for i in range(12):
        for j in range(6):
            a, b = im.crop((i*100, j*112, i*100+100, j*112+112)).getextrema()
            n += max(abs(a-bg), abs(b-bg)) < 14
    return n / 72



def empty_block(png):
    """Share of the content zone taken by the largest empty rectangle, in a grid of 12 by 6 cells."""
    from PIL import Image
    im = Image.open(png).convert('L').resize((1600, 900)).crop((56, 126, 1544, 846))
    bg, g = im.getpixel((1, 1)), []
    for j in range(6):
        g.append([])
        for i in range(12):
            a, b = im.crop((i*124, j*120, i*124+124, j*120+120)).getextrema()
            g[-1].append(max(abs(a-bg), abs(b-bg)) < 14)
    best = 0
    for y0 in range(6):
        for y1 in range(y0, 6):
            run = 0
            for x in range(12):
                run = run + 1 if all(g[y][x] for y in range(y0, y1+1)) else 0
                best = max(best, run * (y1-y0+1))
    return best / 72


def dark_share(png):
    """Share of the page in dark or strong colour."""
    from PIL import Image
    im = Image.open(png).convert('RGB').resize((800, 450))
    d = im.tobytes()
    return sum((d[i]+d[i+1]+d[i+2]) / 3 < 110 or max(d[i:i+3]) - min(d[i:i+3]) > 120 for i in range(0, len(d), 3)) / (len(d) / 3)


def variety(d, body, breaks, exhibits):
    """(faults, warnings) of a rendered pack. The limits come from packs that were judged by senior readers."""
    html = {n: open(os.path.join(d, n + '.html'), encoding='utf-8').read() for n in body if os.path.exists(os.path.join(d, n + '.html'))}
    n, bad, warn = len(html), [], []
    for k in breaks:
        p = os.path.join(d, k + '.png')
        if os.path.exists(p) and empty_share(p) > .62:
            bad.append(f'{k}: {empty_share(p):.0%} of the section break is empty. At most 62%')
    if n < 6:
        return bad, warn
    F = Counter(family(e) for e in exhibits if e['page'] in html)
    rows, bars, tot = sum(map(filled_rows, html.values())), F['bar or column'], sum(F.values())
    if rows > n / 3:
        bad.append(f'{rows} of {n} pages stand on filled rows, so the pack looks like a table. At most 1 in 3')
    if tot and bars > tot * .6:
        bad.append(f'{bars} of {tot} exhibits are bars or columns. At most 60%')
    notes, words = sum(map(icon_list, html.values())), st.median(len(sub(s).split()) for s in html.values())
    if notes > n / 2:
        warn.append(f'{notes} of {n} pages carry a list of icons with notes')
    if words > 22:
        warn.append(f'sub-headlines have {words:.0f} words in the middle. Aim for 20')
    return bad, warn
