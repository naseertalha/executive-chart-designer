"""Executive Chart Designer: rendering kit for 1600 x 900 executive pages.

The kit gives primitives and checks; exhibits.py builds finished exhibit types on them.
Every deck composes its own pages; never copy an earlier deck's page code.

Setup once:  bash setup.sh   (installs Playwright, Pillow, Roboto Condensed and Tabler icons into ~/.ecd)

Usage
    import kit as K, exhibits as X
    K.configure(deck='Deck Title', colours=K.make_palette('#17365D', problem='#A8472E'), work='work.json')
    h, s = X.stacked_100(...)                       # or K.rect, K.ln, K.tx for a picture of your own
    K.exhibit('p05', 'Demand met by income group, %', 'Stacked bar, 100%', 'Stacked bar, 100%', rows,
              compares='the share met in each group with full supply', facts=['F03', 'F04'], scale_from=0, source='Publisher (2025), Title (p.4)')
    K.add('p05', K.page(5, 'Slide Topic', 'Sub-headline stating the conclusion', h, s, 'Source  Publisher (2025), Title (p.4)'))
    K.run()            # renders out/p05.png and prints any fault

run() refuses to render while `preflight.py plan` reports a fault, and it renders 1 content page only while a difficult
pack waits for the user's answer to the first cut. It checks what is really drawn: words on words, a line through a word,
words over the edge of a bar or too close to an icon, page edges, text size, punctuation, tone, the length of the
sub-headline, icons, colours without a role, and every figure against the facts and estimates in work.json.
A clean run proves tidiness only, not quality.
"""
from urllib.parse import quote
import re
import json
import os
import sys
from playwright.sync_api import sync_playwright

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import preflight                                                                    # noqa: E402
from pagecheck import JS, page_faults, line_charts, empty_block, gap as gap_lab     # noqa: E402

HOME = os.path.expanduser(os.environ.get('ECD_HOME', '~/.ecd'))
FONTS = os.path.join(HOME, 'fonts')
ICONS = os.path.join(HOME, 'icons', 'outline')
L, R = 56, 1544            # left and right margins of the content area
W = '#FFFFFF'


def _mix(a, b, t):
    a = [int(a[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return '#' + ''.join(f'{round(x + (y - x) * t):02X}' for x, y in zip(a, b))


def _readable(c):
    """Darken a grey until small text in it reads on white (contrast of 7 to 1), then return it."""
    for i in range(20):
        g = _mix(c, '#000000', i * 0.05)
        ch = [int(g[k:k + 2], 16) / 255 for k in (1, 3, 5)]
        ch = [v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4 for v in ch]
        if 0.2126 * ch[0] + 0.7152 * ch[1] + 0.0722 * ch[2] <= 0.1:
            return g
    return g


def roles(*cols):
    """Allow extra colours with a role of their own: the categories of a risk matrix, 5 at most."""
    if len(set(cols)) > 5:
        raise ValueError('5 categories at most')
    ROLE.update(str(c).upper() for c in cols)


def make_palette(accent, grey='#6F675F', ink='#2D2926', problem='#A8472E'):
    """Accent ramp (A, AD, A2 to A5) and grey ramp (G1 to G5) from 1 accent and 1 grey.
    The accent marks the subject of the headline, grey is comparison and context, and P (with P2 to P4) marks a
    problem, a gap or a loss and nothing else."""
    return dict(A=accent, AD=_mix(accent, '#000000', .3), A2=_mix(accent, W, .25), A3=_mix(accent, W, .5),
                A4=_mix(accent, W, .8), A5=_mix(accent, W, .9), INK=ink, G1=_readable(grey), G2=_mix(grey, W, .35),
                G3=_mix(grey, W, .6), G4=_mix(grey, W, .8), G5=_mix(grey, W, .9),
                P=problem, P2=_mix(problem, W, .25), P3=_mix(problem, W, .5), P4=_mix(problem, W, .8))


# defaults so that the module imports before configure() is called
globals().update(make_palette('#1F4E79'))
DECK, OUT, ALLOW, CSS, DEFS, WORK, SCENES = '', 'out', (), '', '', None, False
ROLE = set()   # every colour with a role: the palette, plus the categories of a risk matrix
REG, EST = {}, {}   # facts: id -> exact source wording; estimates: the deck's own figures


def configure(deck, colours=None, out='out', allow_words=(), work='work.json', illustrated=False):
    """Set the deck title, palette and output folder, and load the facts and estimates from work.json.
    allow_words: phrases that hold a number word or a pronoun legitimately (a product name, say).
    illustrated: True only when the user chose an illustrated look, so drawn objects may be higher than 90 px."""
    global DECK, OUT, ALLOW, CSS, DEFS, WORK, SCENES
    pal = colours or make_palette('#1F4E79')
    globals().update(pal)
    ROLE.clear()
    ROLE.update(c.upper() for c in pal.values())
    ROLE.add(W)
    DECK, OUT, ALLOW, WORK, SCENES = deck, out, tuple(allow_words), work, illustrated
    os.makedirs(OUT, exist_ok=True)
    REG.clear()
    EST.clear()
    if work and os.path.exists(work):
        w = json.load(open(work, encoding='utf-8'))
        register(*({f['id']: f['text'] for f in w.get(k, []) if f.get('text') and not f['text'].startswith('<')} for k in ('facts', 'estimates')))
    face = 'file:///' + quote(FONTS.replace(os.sep, '/').lstrip('/'), safe='/:')          # 3 slashes, or Windows finds no font
    ff = ''.join(f"@font-face{{font-family:RC;font-weight:{w};src:url('{face}/roboto-condensed-latin-{w}-normal.woff2')}}"
                 for w in (300, 400, 700))
    CSS = (f"<style>{ff}*{{box-sizing:border-box}} body{{margin:0;width:1600px;height:900px;position:relative;overflow:hidden;"
           f"font-family:RC,'Arial Narrow',sans-serif;font-weight:300;color:{INK}}} .t{{position:absolute;line-height:1.26}} "
           f"svg{{position:absolute;left:0;top:0}} b{{font-weight:400}} .a{{color:{A};font-weight:400}}</style>")
    mk = ''.join(f"<marker id='{i}' viewBox='0 0 10 10' refX='8.5' refY='5' markerWidth='5.5' markerHeight='5.5' orient='auto'>"
                 f"<path d='M0,1 L9,5 L0,9 z' fill='{c}'/></marker>" for i, c in (('aa', A), ('ag', G1), ('al', G2), ('ap', P)))
    pt = ''.join(f"<pattern id='{i}' width='6' height='6' patternUnits='userSpaceOnUse' patternTransform='rotate(45)'>"
                 f"<line x1='0' y1='0' x2='0' y2='6' stroke='{c}' stroke-width='1.3'/></pattern>" for i, c in (('ha', A3), ('hg', G3), ('hp', P3)))
    DEFS = f'<defs>{mk}{pt}</defs>'


def _keep(t):
    """keep hyphenated words and page references from breaking across lines"""
    if '<' in t:
        return t
    t = re.sub(r'\b([A-Za-z0-9$]+(?:-[A-Za-z0-9]+)+)\b', lambda m: "<span style='white-space:nowrap'>" + m.group(1) + "</span>", t)
    t = re.sub(r' \(((?:p\.|pp\.|page|pages)[^)]*)\)', lambda m: "&nbsp;<span style='white-space:nowrap'>(" + m.group(1) + ")</span>", t)
    return t


# ---------- fact register (labels come from here, so qualifiers cannot be dropped)
QUAL = r'(approximately|about|around|over|nearly|almost|roughly|just over|just under|less than|more than|up to|at least|close to|some|an estimated)'


def register(facts, estimates=()):
    """Load the facts {id: exact wording} and the deck's own estimates {id: wording}. run() then flags any figure on a
    page that is in neither, and any fact shown without its qualifier. configure() does this from work.json."""
    REG.update(facts)
    EST.update(dict(estimates))


def f(fid):
    """The register's exact wording for a fact id, for use in labels."""
    return REG.get(fid) or EST[fid]


CUR = r'(?:USD\s+|EUR\s+|GBP\s+|[$€£])?'


def number_rules(reg):
    """A qualifier is required only when every fact that holds the figure carries one."""
    seen = {}
    for t in reg.values():
        for m in re.finditer(r'(?:' + QUAL + r'\s+)?' + CUR + r'(\d[\d.,]*%?)', t, re.I):
            seen.setdefault(m.group(2).rstrip('.,'), set()).add((m.group(1) or '').lower())
    return {n: sorted(q) for n, q in seen.items() if '' not in q}


def _numcheck(texts):
    if not REG and not EST and WORK is None:                 # a pack with no fact listed may show no figure
        return []
    every = set(re.findall(r'\d[\d.,]*%?', ' '.join(list(REG.values()) + list(EST.values()))))
    every = {n.rstrip('.,') for n in every}
    rules = number_rules({**REG, **EST})
    iss = []
    for t in texts:
        t = re.sub(r'\b\d{1,2}:\d{2}\b', '', t)
        for m in re.finditer(r'(?<![\w.])[+-]?(\d[\d.,]*%?)', t):
            n = m.group(1).rstrip('.,')
            if re.fullmatch(r'(19|20)\d\d|\d|0\d', n):
                continue
            if n not in every and n.rstrip('%') not in every and n + '%' not in every:
                iss.append(('figure in neither facts nor estimates', n, t[:40]))
            elif n in rules and not re.search(QUAL + r'\s+' + CUR + r'[+-]?$', t[max(0, m.start(1) - 24):m.start(1)], re.I):
                iss.append(('qualifier dropped', f'{rules[n][0]} {n}', t[:40]))
    return iss


# ---------- drawing primitives (text is HTML; shapes are SVG strings)
def tx(x, y, w, t, size=15, col=None, wt=300, extra='', align='left', chk=True):
    c = 't chk' if chk else 't'
    return (f"<div class='{c}' style='left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;font-size:{size}px;color:{col or INK};"
            f"font-weight:{wt};text-align:{align};text-wrap:balance;{extra}'>{_keep(t)}</div>")


def tc(x, yc, w, t, size=15, col=None, wt=300, extra='', align='left'):
    """Text centred on the line yc. Place every cell of a row with the same yc, so that the row shares 1 line."""
    return tx(x, yc, w, t, size, col, wt, 'transform:translateY(-50%);' + extra, align)


def ln(pts, col=None, w=1, dash=None, cap='butt', op=1, marker=None):
    d = 'M' + ' L'.join(f'{a:.1f} {b:.1f}' for a, b in pts)
    da = f" stroke-dasharray='{dash}'" if dash else ''
    mk = f" marker-end='url(#{marker})'" if marker else ''
    return (f"<path d='{d}' fill='none' stroke='{col or G3}' stroke-width='{w}' stroke-opacity='{op}' "
            f"stroke-linecap='{cap}' stroke-linejoin='round'{da}{mk}/>")


def path(d, col='none', w=1, fill='none', op=1, fop=1, dash=None):
    da = f" stroke-dasharray='{dash}'" if dash else ''
    return (f"<path d='{d}' fill='{fill}' fill-opacity='{fop}' stroke='{col}' stroke-width='{w}' stroke-opacity='{op}' "
            f"stroke-linejoin='round' stroke-linecap='round'{da}/>")


def poly(pts, fill, stroke='none', sw=0.8, op=1):
    p = ' '.join(f'{a:.1f},{b:.1f}' for a, b in pts)
    return f"<polygon points='{p}' fill='{fill}' fill-opacity='{op}' stroke='{stroke}' stroke-width='{sw}' stroke-linejoin='round'/>"


def rect(x, y, w, h, fill, rx=0, stroke=None, sw=1, op=1):
    st = f" stroke='{stroke}' stroke-width='{sw}'" if stroke else ''
    return f"<rect x='{x:.1f}' y='{y:.1f}' width='{max(w, 0):.1f}' height='{max(h, 0):.1f}' rx='{rx}' fill='{fill}' fill-opacity='{op}'{st}/>"


def dot(x, y, r, fill, stroke=None, sw=1.5, op=1):
    st = f" stroke='{stroke}' stroke-width='{sw}'" if stroke else ''
    return f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{r:.2f}' fill='{fill}' fill-opacity='{op}'{st}/>"


def chevron(x, y, w, h, fill, notch=18, last=False, first=False):
    """Value-chain step. The final step (last=True) has an indented left edge and a FLAT right edge, never an arrow point."""
    lft = [(x, y), (x, y + h)] if first else [(x, y), (x + notch, y + h / 2), (x, y + h)]
    rgt = [(x + w, y + h), (x + w, y)] if last else [(x + w, y + h), (x + w + notch, y + h / 2), (x + w, y)]
    return poly(lft + rgt, fill)


# ---------- icons (Tabler outline, drawn plain in the palette)
_cache, _IC = {}, []


def ti(name, x, y, size, col=None, sw=1.5):
    """Line icon of `size` px (48 to 90) with its top left at (x, y)."""
    _IC.append((name, size))
    p = os.path.join(ICONS, f'{name}.svg')
    if p not in _cache:
        if not os.path.exists(p):
            near = sorted(f[:-4] for f in os.listdir(ICONS) if any(w in f for w in name.split('-') if len(w) > 2))[:12] if os.path.isdir(ICONS) else []
            raise FileNotFoundError(f"icon {name} not found. Similar names: {', '.join(near) or 'none, run setup.sh'}")
        s = open(p, encoding='utf-8').read()
        s = re.sub(r"<path stroke=\"none\" d=\"M0 0h24v24H0z\" fill=\"none\"\s*/>", "", s)
        inner = re.search(r'<svg[^>]*>(.*)</svg>', s, re.S).group(1)
        _cache[p] = re.sub(r'<g [^>]*>', '<g>', inner)
    k = size * 1.2 / 24
    x, y = x - size * 0.1, y - size * 0.1
    return (f"<g transform='translate({x:.1f},{y:.1f}) scale({k:.4f})' fill='none' stroke='{col or A}' "
            f"stroke-width='{sw / k:.2f}' stroke-linecap='round' stroke-linejoin='round'>{_cache[p]}</g>")


def drawn(name, inner, x, y, size, col=None, sw=1.5):
    """Line icon from your own paths on the 24-unit grid of the icon set, for an object the set does not have."""
    _IC.append((name, size))
    k = size * 1.2 / 24
    return (f"<g transform='translate({x - size * .1:.1f},{y - size * .1:.1f}) scale({k:.4f})' fill='none' stroke='{col or A}' "
            f"stroke-width='{sw / k:.2f}' stroke-linecap='round' stroke-linejoin='round'>{inner}</g>")


_OBJ = []


def obj(name, svg, w, h, scene=''):
    """Record the size of a drawn object. Above 90 px it needs `scene`: 1 line that says which facts its parts carry
    (the signature slide, or a scene in which parts are lit or coloured by a fact)."""
    _OBJ.append((name, w, h, scene))
    return svg


# ---------- page furniture
def H(t, x, y, w, size=16, col=None):
    """Exhibit heading with a full-width underline. Returns (html, svg)."""
    return tx(x, y, w, t, size, col or INK, 400), ln([(x, y + 26), (x + w, y + 26)], G3, 1.2)


def legend(items, x, y, size=13, gap=30):
    """Key at the bottom of an exhibit. Every exhibit that encodes meaning by colour, count, symbol, fill or size carries
    one, and each mark is the same shape as on the chart. items: (mark, colour, label); mark is 'sq', 'dot', 'line', 'dash',
    'arrow', 'hatch' (accent), 'hatchg' (grey), 'hatchp' (problem), 'ring', 'half', 'diamond', 'ringdiamond', 'triangle',
    'tint' (pale fill with an outline), 'bubble' (2 circles for size) or 'icon:name'. Colours come from the palette, and
    2 colours that look alike are refused. Returns (html, svg)."""
    solid = [c for m, c, _ in items if m in ('sq', 'dot') and str(c).startswith('#')]
    for i, a in enumerate(solid):
        for b in solid[i + 1:]:
            if a.upper() != b.upper() and gap_lab(a, b) < 15:
                _LEG.append(('legend colours too close', a, b, round(gap_lab(a, b))))
    h = s = ''
    cx = x
    for mark, col, label in items:
        c, my, mw = cx + 7, y + 9, 20
        if mark == 'sq':
            s += rect(cx, y + 3, 12, 12, col)
        elif mark == 'tint':
            s += rect(cx, y + 3, 12, 12, _mix(col, W, .8), stroke=col, sw=1)
        elif mark == 'dot':
            s += dot(c, my, 6, col)
        elif mark == 'ring':
            s += dot(c, my, 5.5, W, stroke=col, sw=1.8)
        elif mark == 'half':
            s += dot(c, my, 5.5, W, stroke=col, sw=1.8) + path(f'M{c} {my - 5.5} A5.5 5.5 0 0 1 {c} {my + 5.5} Z', fill=col)
        elif mark in ('diamond', 'ringdiamond'):
            s += poly([(c, my - 7), (c + 7, my), (c, my + 7), (c - 7, my)], col if mark == 'diamond' else W, col, 1.6)
        elif mark == 'triangle':
            s += poly([(c, my - 6), (c + 7, my + 6), (c - 7, my + 6)], col)
        elif mark == 'bubble':
            s += dot(cx + 5, my + 4, 4, W, stroke=col, sw=1.4) + dot(cx + 22, my, 9, W, stroke=col, sw=1.4)
            mw = 38
        elif mark.startswith('icon:'):
            _IC_KEEP = list(_IC)
            s += ti(mark[5:], cx - 2, y - 3, 22, col, 1.3)
            _IC[:] = _IC_KEEP
            mw = 28
        elif mark in ('line', 'dash', 'arrow'):
            s += ln([(cx, my), (cx + 18, my)], col, 2 if mark != 'line' else 2.5, dash='4 3' if mark == 'dash' else None,
                    marker=('ap' if col == P else 'al' if col == G2 else 'aa') if mark == 'arrow' else None)
            mw = 26
        elif mark in ('hatch', 'hatchg', 'hatchp'):
            s += rect(cx, y + 3, 12, 12, {'hatch': 'url(#ha)', 'hatchg': 'url(#hg)', 'hatchp': 'url(#hp)'}[mark], stroke=col, sw=0.8)
        else:
            raise ValueError(f'legend mark {mark} is not known')
        tw = int(len(re.sub('<[^>]+>', '', label)) * size * 0.43) + 10
        h += tx(cx + mw, y, tw, label, size, G1, extra='white-space:nowrap')
        cx += mw + tw + gap
    return h, s


_LEG = []


def page(num, topic, sub, body, svg, src, bg=None):
    """Content page shell: 'Deck title | Slide topic', conclusion sub-headline, exhibit, 1-line footnote, page number.
    No list of sections stands on a content slide: the section breaks carry the structure."""
    src = src.replace('Source ', f"<span style='color:{INK};font-weight:400'>Source</span>&nbsp;&nbsp;", 1)
    return f"""<!DOCTYPE html><html><head><meta charset='utf-8'>{CSS}</head><body style='background:{bg or W}'>
<svg width='1600' height='900' viewBox='0 0 1600 900'>{DEFS}{svg}</svg>
<div class='t chk' style='left:{L}px;top:42px;font-size:25px;font-weight:400;white-space:nowrap;color:{A}'>{DECK}&nbsp;&nbsp;|&nbsp;&nbsp;{topic}</div>
<div class='t chk' id='sub' style='left:{L}px;top:80px;width:1488px;font-size:22px;font-weight:400;line-height:1.2;color:{INK}'>{sub}</div>
{body}
<div class='t chk' id='foot' style='left:{L}px;top:857px;font-size:11px;color:{G1};line-height:1.25;white-space:nowrap'>{src}</div>
<div class='t' style='left:{R - 60}px;top:856px;width:60px;font-size:13px;color:{A};font-weight:400;text-align:right'>{num}</div>
</body></html>"""


def full(body, svg, bg=None):
    """Free page (cover, section break, close) with no shell. Compose each one for the topic of the pack: no layout is given."""
    return f"""<!DOCTYPE html><html><head><meta charset='utf-8'>{CSS}</head><body style='background:{bg or G4}'>
<svg width='1600' height='900' viewBox='0 0 1600 900'>{DEFS}{svg}</svg>{body}</body></html>"""


# ---------- build routes (every exhibit must be rebuildable in think-cell or native Excel)
_SEEN = set()


def exhibit(page, title, thinkcell, excel, data, shapes='', source='', compares='', facts=(), concept=False,
            scale_from=None, rounded=False):
    """Record an exhibit. Call once per exhibit.
    thinkcell / excel: the closest chart type and settings, so that the user can rebuild it natively.
    data: list of rows, first row = headers, exactly the numbers the exhibit draws.
    shapes: anything drawn as PowerPoint shapes on top.
    compares: what the reader compares, "___ with ___". facts: the ids in work.json behind its marks.
    scale_from: the value at which the scale of the bars starts. A bar, a column or a waterfall starts at 0.
    A waterfall is recorded as [label, signed value]: the start, the steps, the end, as printed. Set rounded=True when the
    source rounds its own parts, and say so on the page.
    concept: True for a picture without scale, values or invented sizes; its title ends with 'Illustrative'.
    finalize.py turns these into Build Sheet.md and Exhibit Data.xlsx."""
    if re.search(r'not to scale|own reading', f'{shapes} {source} {title}', re.I):
        raise ValueError(f'{page}: a size without a figure is not drawn. Use the figures, or a mark without a size')
    if WORK and not compares.strip():
        raise ValueError(f'{page}: finish the sentence "The reader compares ___ with ___" (compares=)')
    if re.search(r'\bas .+ (changes|rises|falls|grows)\b|\bdepends on\b', compares, re.I):
        raise ValueError(f'{page}: "{compares}" is a calculation and not a comparison. Show 2 to 4 named cases as bars')
    e = dict(page=page, title=title, thinkcell=thinkcell, excel=excel, data=data, shapes=shapes, source=source,
             compares=compares, facts=list(facts), concept=concept, scale_from=scale_from, rounded=rounded)
    bad = line_charts([e]) + (preflight.scale_faults([e]) + preflight.bridge_faults([e]) if WORK else [])
    if bad and not concept:
        raise ValueError(bad[0])
    f = os.path.join(OUT, 'exhibits.json')
    ex = json.load(open(f, encoding='utf-8')) if os.path.exists(f) else []
    ex = [x for x in ex if x['page'] != page or (page in _SEEN and x['title'] != title)]   # a redrawn page starts empty
    _SEEN.add(page)
    ex.append(e)
    json.dump(ex, open(f, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)


# ---------- render with checks
_JOBS = []
NUMW = r'\b(one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|twenty|thirty|hundred|thousand|million|billion|half|double|twice|triple)\b'


def add(name, html):
    _JOBS.append((name, html, list(_IC), list(_OBJ), list(_LEG)))
    _IC.clear()
    _OBJ.clear()
    _LEG.clear()


BANNED = re.compile(r"how to read it|what this means for|a fair bet|the money this pack|do it when|left over|still missing|\ba bet\b|\bstuff\b|"
                    r"\bthings?\b|\ba lot\b|\breally\b|\bvery\b|in order to|it is important to note", re.I)


def subcheck(s):
    """The sub-headline is 1 conclusion (language.md, section 1)."""
    iss, n = [], len(s.split())
    if n > 24:
        iss.append(('sub-headline over 24 words', n))
    if re.search(r',? so (?!far|much|many|long|that)', s):
        iss.append(('sub-headline joins 2 facts with "so"', s[:40]))
    t = re.sub(r'\bfrom \S+ to \S+|\b(?:19|20)\d\d\b|\b[A-Za-z]+\d+\S*|\b\d+[A-Za-z-]+\w*', ' ', s)
    fig = re.findall(r'(?<![\w.])[$€£]?\d[\d.,]*', t)
    if len([f for f in fig if not re.fullmatch(r'[1-9]', f)]) > 2:
        iss.append(('sub-headline holds more than 2 figures', len(fig)))
    if s.strip().endswith('?'):
        iss.append(('sub-headline asks a question', s[:40]))
    return iss


def textcheck(texts):
    iss = []
    for t in texts:
        s = t.strip()
        for a in ALLOW:
            s = s.replace(a, '')
        if '\u2013' in s or '\u2014' in s or ' - ' in s:
            iss.append(('dash', s[:40]))
        if re.search(r'[A-Za-z\)%]\.(\s|$)', s):
            iss.append(('fullstop', s[:50]))
        if ':' in re.sub(r'\b\d{1,2}:\d{2}\b', '', s):
            iss.append(('colon', s[:40]))
        m = re.search(r"(?<![\w-])(?:[Yy]ou|[Yy]ours?|[Mm]y|[Oo]urs?|[Ww]e|I|us)(?![\w-])", re.sub(r'\u201c.*?\u201d', '', s))          # a quote may say I
        if m:
            iss.append(('speaks to the reader or as the author', m.group(0), s[:40]))
        m = BANNED.search(s) if len(s.split()) > 2 else None        # 'Very high' is a level of a scale
        if m:
            iss.append(('casual or empty phrase', m.group(0), s[:40]))
        m = re.search(NUMW, s, re.I)
        if m:
            iss.append(('numword', m.group(0), s[:40]))
    return iss


def _gate(content):
    """Thinking first: nothing is rendered while the plan has a fault, and a difficult pack stops after its first cut."""
    if WORK is None:                               # only for library_selftest.py and the gallery; finalize.py still checks
        return
    if not os.path.exists(WORK):
        raise SystemExit(f'STOP. {WORK} is missing. Run preflight.py new, then understand, think and attack before drawing')
    w = preflight.load(WORK)
    bad = preflight.plan_faults(w)
    if bad:
        raise SystemExit('STOP. The thinking is not finished, so no page is drawn:\n' + '\n'.join(bad))
    if not preflight.is_small(w) and (preflight.points(w) or 0) >= 4 and not preflight.first_cut_ok(w):
        f = os.path.join(OUT, 'text.json')
        seen = set(json.load(open(f, encoding='utf-8'))) if os.path.exists(f) else set()
        if len(seen | set(content)) > 1:
            raise SystemExit('STOP. ' + preflight.FIRST_CUT)


def run(verbose=True, numok=()):
    """Render every page added since the last run to OUT/<name>.png and check it.
    numok: page names allowed to carry number words (for example a cover quoting a title)."""
    _gate([j[0] for j in _JOBS])
    keep = {}
    for n in ('icons', 'text', 'tops', 'checks', 'large'):
        f = os.path.join(OUT, n + '.json')
        keep[n] = json.load(open(f, encoding='utf-8')) if os.path.exists(f) else {}
    res = {}
    with sync_playwright() as p:
        cf = os.path.join(HOME, 'chrome')          # the browser that setup.sh found on this computer
        chrome = os.environ.get('ECD_CHROME') or (open(cf, encoding='utf-8').read().strip() if os.path.exists(cf) else None)
        b = p.chromium.launch(executable_path=chrome)
        pg = b.new_page(viewport={'width': 1600, 'height': 900}, device_scale_factor=2)
        for name, html, ics, objs, leg in _JOBS:
            f = os.path.abspath(os.path.join(OUT, f'{name}.html'))
            open(f, 'w', encoding='utf-8').write(html)
            pg.goto('file:///' + f.replace(os.sep, '/').lstrip('/'))
            pg.evaluate("document.fonts.ready")
            pg.wait_for_timeout(120)
            if not pg.evaluate("[...document.fonts].some(f => f.status === 'loaded')"):
                raise RuntimeError(f'the font did not load from {FONTS}. Run scripts/setup.sh again')
            rr = pg.evaluate(BOXES)
            drawn_now = pg.evaluate(JS)
            pg.screenshot(path=os.path.join(OUT, f'{name}.png'))
            shell = any(r['id'] == 'sub' for r in rr)                 # a content page, not a cover or a section break
            iss = list(leg)
            for r in rr:
                if r['x'] < 30 or r['y'] < 24 or r['x'] + r['w'] > 1570 or r['y'] + r['h'] > 894:
                    iss.append(('bounds', r['t']))
                if r['sw'] > r['cw'] + 1:
                    iss.append(('overflow', r['t']))
                if r['id'] == 'foot' and r['w'] > 1420:
                    iss.append(('footer>1420', int(r['w'])))
                if r['id'] != 'foot' and r['fs'] < 13:
                    iss.append(('text<13px', r['t']))
            iss += page_faults(drawn_now)
            words = [r['full'] for r in rr if r['id'] != 'foot']
            iss += [x for x in textcheck(words) + _numcheck(words) if not (x[0] == 'numword' and name in numok)]
            iss += [('not to scale', r['full'][:40]) for r in rr if re.search(r'not to scale|own reading', r['full'], re.I)]
            names = [n for n, _ in ics]
            if any(s < 48 or s > 90 for _, s in ics):
                iss.append(('iconsize', [s for _, s in ics if s < 48 or s > 90]))
            dup = sorted(set(n for n in names if names.count(n) > 1))
            if dup:
                iss.append(('icondup', dup))
            if shell:
                iss += subcheck(next(r['full'] for r in rr if r['id'] == 'sub'))
                if not ics and not objs and WORK:
                    iss.append(('no icon on the page',))
                iss += [('drawn object over 90 px without a fact behind its parts', n, int(h)) for n, w, h, sc in objs if h > 90 and not sc and not SCENES]
                cols = {c.upper() for c in re.findall(r"(?:fill|stroke)='(#[0-9A-Fa-f]{6})'|color:(#[0-9A-Fa-f]{6})", re.sub(r'<style>.*?</style>', '', html, flags=re.S)) for c in c if c}
                odd = sorted(cols - ROLE)
                if odd:
                    iss.append(('colour without a role', odd[:4]))
                if empty_block(os.path.join(OUT, f'{name}.png')) > .25:
                    iss.append(('empty area over a quarter of the content', f"{empty_block(os.path.join(OUT, f'{name}.png')):.0%}"))
            weak_icons = sorted(set(names) & set(WEAK))
            if weak_icons:
                iss.append(('weak icon, see icons.md', weak_icons))
            keep['icons'][name], keep['checks'][name] = ics, [' '.join(map(str, x)) for x in iss]
            keep['text'][name] = ' '.join(r['full'] for r in rr)
            keep['tops'][name] = ' '.join(r['full'] for r in rr if r['y'] < 78)
            keep['large'][name] = pg.evaluate(LARGE)
            res[name] = iss
            if verbose:
                print(name, 'OK' if not iss else iss)
        b.close()
    for n, d in keep.items():
        json.dump(d, open(os.path.join(OUT, n + '.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    _JOBS.clear()
    return res


WEAK = ('droplet', 'percentage', 'scale', 'trending-up', 'chart-line', 'key', 'arrow-back-up', 'container', 'stack-2')
LARGE = r"""()=>{const o=[]; document.querySelectorAll('.t').forEach(e=>{ if(e.id==='sub'||e.id==='foot'||e.getBoundingClientRect().top<78) return;
 const w=document.createTreeWalker(e,NodeFilter.SHOW_TEXT); let k; while(k=w.nextNode())
   if(/\d/.test(k.textContent)&&parseFloat(getComputedStyle(k.parentElement).fontSize)>=20) o.push(k.textContent.replace(/\s+/g,' ').trim()); });
 return o}"""          # numbers in large type, for the stranger test
BOXES = r"""()=>[...document.querySelectorAll('.chk')].map(e=>{const r=e.getBoundingClientRect(),c=e.cloneNode(true);
 c.querySelectorAll('sup').forEach(s=>s.remove());
 return {t:e.innerText.slice(0,40),full:c.textContent.replace(/\s+/g,' '),x:r.left,y:r.top,w:r.width,h:r.height,
 sw:e.scrollWidth,cw:e.clientWidth,id:e.id,fs:parseFloat(getComputedStyle(e).fontSize)}})"""
