"""Checks that stop a build. The builder fills work.json as the work goes on, and these checks read it.

python3 preflight.py new --slides 14        write an empty work.json
python3 preflight.py request                before the first search: the request card
python3 preflight.py journey                before a customer journey map is drawn
python3 preflight.py plan                   before the first page is drawn (kit.py refuses to render until it passes)
python3 preflight.py final                  on the finished pages (finalize.py runs it first)

They stop a skipped step. They do not judge taste, and they cannot tell whether an answer is true."""
import json
import os
import re
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from request import check_request          # noqa: E402
from thinking import check_thinking        # noqa: E402
from use import check_use, flat            # noqa: E402
from vague import weak                     # noqa: E402

FURNITURE = ('cover', 'break', 'conclusion', 'notes')
ROLES = ('subject', 'context', 'problem', 'category')


# ---------------------------------------------------------------- money, journeys, agreement between pages
def yearly_cost(money, life, rate):
    """Yearly amount that repays `money` over `life` years and earns `rate` on it."""
    return money * rate / (1 - (1 + rate) ** -life)


def check_value_plan(plan):
    """A plan that promises money. plan: measure (name, formula, capital, rate, why, page) and steps."""
    out, m = [], plan.get('measure', {})
    for k in ('name', 'formula', 'capital', 'rate', 'why', 'page'):
        if not m.get(k):
            out.append(f"measure of value: '{k}' is missing")
    rate, bases = m.get('rate') or 0, {}
    for s in plan['steps']:
        n = s['name']
        if not s.get('page'):
            out.append(f"{n}: a step of the calculation has no page that explains it")
        if s['kind'] == 'baseline':
            continue
        if s.get('capital') is None:
            out.append(f"{n}: the money it needs is not stated")
        elif s['capital'] and s.get('life'):
            c = yearly_cost(s['capital'], s['life'], rate) if rate else s['capital'] / s['life']
            if s.get('proved', s['value']) <= c:
                out.append(f"{n}: brings {s.get('proved', s['value']):.0f} on the evidence shown and costs {c:.0f} a year, so it creates no value")
            elif not s.get('net'):
                out.append(f"{n}: shown before its yearly cost of {c:.0f}")
        elif s['capital'] and s.get('long_term'):
            out.append(f"{n}: long-term money without a life")
        if s.get('status') not in ('new', 'announced', 'contracted'):
            out.append(f"{n}: new, announced or contracted?")
        if s['kind'] == 'lever' and weak(s.get('mechanism'), 15):
            out.append(f"{n}: nothing says what changes in daily work and how that gives the amount")
        if s.get('changes_volume') and weak(s.get('response'), 15):
            out.append(f"{n}: volume or price changes, but customers do not react")
        if s.get('against') is None and s['kind'] == 'comparison':
            out.append(f"{n}: compared with what?")
        b = s.get('base')
        if b:
            if b in bases:
                out.append(f"{n}: uses the same base as {bases[b]} ({b})")
            bases.setdefault(b, n)
    return out


def check_journey(j):
    """Faults in the data of a customer journey map, found before the page is drawn."""
    out, s = [], j['steps']
    names, c = [x['name'] for x in s], j.get('customer', {})
    for k in ('who', 'goal', 'share', 'value'):
        if not c.get(k):
            out.append(f"customer: '{k}' is missing")
    if not 8 <= len(s) <= 14:
        out.append(f"{len(s)} steps. Use 8 to 14, and split a step that hides more than 1 contact")
    scales = {x['measure'] for x in s if x.get('measure')}
    if len(scales) > 1:
        out.append(f"the curve mixes {len(scales)} measures: {', '.join(sorted(scales))}")
    for x in s:
        g = x.get('grade')
        if g not in ('survey', 'reviews', 'operating data', 'judged', 'unknown'):
            out.append(f"{x['name']}: no grade of evidence")
        if g in ('judged', 'unknown') and x.get('verdict') in ('good', 'poor'):
            out.append(f"{x['name']}: called {x['verdict']} without evidence from customers")
        if g in ('judged', 'unknown') and x.get('score') is not None:
            out.append(f"{x['name']}: a score without evidence from customers. Leave it empty, and the map draws it hollow")
        if x.get('quote') and not x.get('quote_source'):
            out.append(f"{x['name']}: quote without a source")
        if g == 'survey' and x.get('score') is None:
            out.append(f"{x['name']}: no score")
    m = j.get('moments', [])
    if not 1 <= len(m) <= 3:
        out.append(f"{len(m)} moments that matter. Choose 1 to 3")
    for k in m:
        if k.get('step') not in names:
            out.append(f"moment '{k.get('step')}' is not a step")
        for f in ('importance', 'gap', 'cause', 'owner', 'improvement', 'value', 'measure_after'):
            if not k.get(f):
                out.append(f"moment '{k.get('step')}': '{f}' is missing")
    for f in j.get('losses_found', []):
        if not f.get('shown'):
            out.append(f"measured loss left out: {f['text']}")
    return out


def check_quantities(q):
    """The same name has 1 value on every page, and a part is never larger than its whole."""
    by, out = {}, []
    for i in q:
        if i['name'] in by and by[i['name']]['value'] != i['value']:
            out.append(f"{i['name']} has 2 values: {by[i['name']]['value']} and {i['value']}")
        by.setdefault(i['name'], i)
        for page, v in i.get('shown', {}).items():
            if v != i['value']:
                out.append(f"{i['name']} is {i['value']}, but page {page} shows {v}")
    for i in q:
        w = i.get('part_of')
        if w and w not in by:
            out.append(f"{i['name']} belongs to {w}, which is not listed")
        elif w and by[w]['unit'] == i['unit'] and i['value'] > by[w]['value']:
            out.append(f"{i['name']} ({i['value']}) is larger than {w} ({by[w]['value']})")
    return out


def _num(s):
    m = re.search(r'-?\d[\d,]*\.?\d*', str(s).replace('\u2212', '-'))
    v = float(m.group(0).replace(',', '')) if m else None
    return -v if v and re.fullmatch(r'\(.*\)', str(s).strip()) else v          # (59) is a loss of 59


def check_sums(sums):
    """Each sum, difference, ratio, share or change is worked out again from the figures as they are printed.
    sums: [{'shown': '24%', 'from': [4.50, 3.63], 'how': 'change', 'page': 4}]. A reader calculates with what is printed."""
    how, out = {'sum': lambda a: sum(a), 'difference': lambda a: a[0] - sum(a[1:]), 'ratio': lambda a: a[0] / a[1],
                'share': lambda a: a[0] / a[1] * 100, 'change': lambda a: (a[0] / a[1] - 1) * 100, 'product': lambda a: a[0] * a[1]}, []
    for s in sums:
        v, d = _num(s['shown']), re.search(r'\.(\d+)', str(s['shown']))
        if s.get('how') not in how:
            out.append(f"sum '{s['shown']}': 'how' must be 1 of {', '.join(how)}")
            continue
        got, step = how[s['how']]([float(x) for x in s['from']]), 10 ** -(len(d.group(1)) if d else 0)
        if v is None or abs(abs(got) - abs(v)) > step * 0.5 + 1e-9 and not s.get('rounded'):
            out.append(f"page {s.get('page', '?')}: '{s['shown']}' does not follow from {s['from']} as printed ({got:.2f}). Show 1 more digit, or set 'rounded' and say so on the page")
    return out


def scale_faults(exhibits):
    """A bar shows its value by its length, so its scale starts at 0."""
    out = []
    for e in exhibits:
        t = re.sub(r'error bars?', '', f"{e['thinkcell']} {e['excel']}".lower())
        if e.get('concept') or not re.search(r'\b(bars?|columns?|waterfall|mekko)\b', t):
            continue
        if re.search(r'gantt|invisible|no fill|table', t) and 'waterfall' not in t:    # a range or a period floats
            continue
        if e.get('scale_from') is None:
            out.append(f"{e['page']} '{e['title']}': say where the scale of the bars starts (scale_from=)")
        elif e['scale_from'] != 0:
            out.append(f"{e['page']} '{e['title']}': the scale starts at {e['scale_from']}. Bars, columns and waterfalls start at 0")
    return out


def bridge_faults(exhibits):
    """Every waterfall is added up again from its own rows: the start plus the steps is the end."""
    out = []
    for e in exhibits:
        if e.get('concept') or 'waterfall' not in f"{e['thinkcell']} {e['excel']}".lower():
            continue
        rows, name = e['data'][1:], f"{e['page']} '{e['title']}'"
        cols = [c for c in zip(*rows)][1:]
        c = next((c for c in cols if all(_num(v) is not None for v in c)), None)
        if c is None or len(c) < 3:
            out.append(f'{name}: record the waterfall as [label, signed value], the start, the steps and the end')
            continue
        v, d = [_num(x) for x in c], re.search(r'\.(\d+)', str(c[-1]))
        room = 10 ** -(len(d.group(1)) if d else 0) * 0.5 * (len(v) if e.get('rounded') else 1) + 1e-9
        run = v[0]
        for x in v[1:-1]:                                  # the same sum with the subtotals left out
            run += 0 if abs(x - run) <= room else x
        if min(abs(sum(v[:-1]) - v[-1]), abs(run - v[-1])) > room:
            out.append(f"{name}: the start and the steps make {sum(v[:-1]):g}, and the end says {c[-1]}")
    return out


def _tokens(s):
    """The numbers in a text, without years."""
    return [t for t in re.findall(r'\d(?:[\d.,]*\d)?', str(s)) if not re.fullmatch(r'(19|20)\d\d', t)]


def stranger_faults(w, body, large, exhibits):
    """The stranger test (SKILL.md, step 8): somebody who saw the picture alone could read the slide."""
    S, out = {s.get('page'): s for s in w.get('stranger', [])}, []
    done = [p for p in body if p['name'] in S]
    if len(body) <= 3:
        out += [f"{p['name']}: no stranger test" for p in body if p not in done]
    elif len(done) < 2:
        out.append('stranger: test the page with the main idea and the hardest page')
    for p in done:
        n, s = p['name'], S[p['name']]
        if s.get('by') not in ('fresh reader', 'builder, notes closed'):
            out.append(f"{n}: stranger test: 'by' is 'fresh reader' or 'builder, notes closed'")
        if weak(s.get('sentence'), 15) or s.get('same_message') is not True:
            out.append(f'{n}: the sentence of the stranger is missing, or is not the sub-headline')
        if flat(s.get('worked_out', '')).strip() != 'nothing':
            out.append(f"{n}: the stranger had to work something out ({s.get('worked_out') or 'no answer'}). Draw it more plainly")
        known = []
        for i in s.get('numbers', []):
            if weak(i.get('meaning'), 5) or weak(i.get('unit'), 1):
                out.append(f"{n}: the stranger could not say what {i.get('shown') or 'a number'} counts, and in which unit")
            else:
                known.append(_tokens(i.get('shown')))
        ends = [str(r[c]) for e in exhibits if e['page'] == n and 'waterfall' in f"{e['thinkcell']} {e['excel']}".lower()
                for r in (e['data'][1], e['data'][-1]) for c in range(1, len(r)) if _num(r[c]) is not None]
        for t in dict.fromkeys(large.get(n, []) + ends):
            q = _tokens(t)
            seen = {x for k in known if k and any(q[i:i + len(k)] == k for i in range(len(q))) for x in k}
            if set(q) - seen:
                out.append(f"{n}: '{t[:40]}' is a main number of the slide, and the stranger test does not explain it")
    return out


def check_events(ev):
    """An event has 1 date on every page."""
    d, out = {}, []
    for e in ev:
        if e['name'] in d and d[e['name']] != e['date']:
            out.append(f"event '{e['name']}' has 2 dates: {d[e['name']]} and {e['date']}")
        d.setdefault(e['name'], e['date'])
    return out


# ---------------------------------------------------------------- the plan
def points(w):
    d = w.get('difficulty', {})
    return sum(bool(v) for v in d.values()) if len(d) == 6 else None


def is_small(w):
    return len([p for p in w.get('pages', []) if p.get('kind') not in FURNITURE]) <= 5


def plan_faults(w):
    try:
        return _plan(w)
    except (KeyError, TypeError, IndexError) as e:
        return [f"work.json: a field is missing or has the wrong form ({type(e).__name__}: {e}). Compare it with the file that 'preflight.py new' writes"]


def _filled(w, small):
    """Every text that a later step relies on is there, and says something."""
    need = {'uses': ('who', 'answer'), 'asked_for': ('words',)}
    if not small:
        need.update(uses=('who', 'answer', 'needs'), sections=('name', 'question', 'before', 'after'), coverage=('q',), terms=('term', 'meaning'))
    if w.get('request_card', {}).get('kind') == 'decision' and not small:
        need.update(questions=('asked', 'rules_out'), options=('name',), conditions=('text',), board_questions=('q',))
    out = [f"{k}: '{f}' of entry {i + 1} is empty or vague" for k, fs in need.items() for i, e in enumerate(w.get(k, [])) for f in fs if weak(e.get(f), 1)]
    out += [f'paper: claim {i + 1} is empty or vague' for i, c in enumerate(w.get('paper', {}).get('claims', [])) if weak(c.get('claim'), 8)]
    out += [f"card: 'not_wanted' is empty"] * weak(w.get('request_card', {}).get('not_wanted'), 3)
    out += [f"pages: '{f}' of page {p.get('n')} is empty or vague" for p in w.get('pages', []) for f in ('name', 'topic') + (() if p.get('kind') in FURNITURE else ('layout', 'family')) if weak(p.get(f), 1)]
    return out + [f"colours: '{k}' is not a hex colour" for k, v in w.get('colours', {}).items() if not re.fullmatch(r'#[0-9A-Fa-f]{6}', str(v))]


def _use_pages(pages, text=lambda p: ''):
    return [dict(p, kind='summary' if p.get('serves') == 'summary' and p.get('kind') not in FURNITURE else p.get('kind', 'content'), text=text(p)) for p in pages]


def _plan(w):
    pages, card, out = w.get('pages', []), w.get('request_card', {}), []
    kind, body = card.get('kind'), [p for p in pages if p.get('kind') not in FURNITURE]
    small, d = is_small(w), points(w)
    if not body:
        return ["pages: empty. Plan the pages first"]
    out += _filled(w, small)
    out += check_request(card, pages)
    if kind not in ('document', 'mechanism', 'topic', 'broad', 'decision'):
        out.append("card: 'kind' is missing. It decides what is asked and what is checked")
    if d is None:
        out.append("difficulty: answer all 6 questions of structure.md with true or false")
    easy = small and (d or 0) <= 3
    paper = dict(w.get('paper', {}))
    for k in ('request', 'role', 'moment', 'scene', 'product', 'reader'):
        paper.setdefault(k, card.get(k))
    paper.setdefault('usual_contents', card.get('contents', []))
    out += check_thinking(paper, small=easy, kind=kind)
    # questions
    if kind == 'decision' and not small:
        qs = w.get('questions', [])
        if not any(q.get('about_result') for q in qs):
            out.append("questions: none is about the result the user hopes for and the use of time or money saved. Ask it, or list your proposed answer")
        for q in qs:
            if weak(q.get('proposed'), 3):
                out.append(f"question '{q.get('asked', '')[:40]}': no proposed answer")
    # structure
    if not small:
        t = w.get('thinking', {})
        for k in ('believes_now', 'can_say_after', 'why_chosen'):
            if weak(t.get(k), 10):
                out.append(f"thinking: '{k}' is empty or vague")
        st = t.get('structures', [])
        if len(st) < 2:
            out.append('thinking: fewer than 2 structures were compared')
        elif len({frozenset(flat(p) for p in s['parts']) for s in st}) < 2:
            out.append('thinking: the structures hold the same parts in another order. Write 1 that is really different')
        for s in st:
            if not 3 <= len(s['parts']) <= 6:
                out.append(f"thinking: a structure has {len(s['parts'])} parts. Use 3 to 6")
        secs = [s['name'] for s in w.get('sections', [])]
        if st and not any(flat(secs) == flat(s['parts']) for s in st):
            out.append('sections: their names are not the parts of the chosen structure')
        if weak(t.get('outline_sent'), 10) and (d or 0) >= 2:
            out.append('thinking: the outline was not sent to the user. Send it, and note here what was sent')
        t2 = [x.get('term') for x in w.get('terms', [])]
        if len(t2) < 5:
            out.append(f'terms: {len(t2)} main terms have a meaning. List about 10, 1 meaning each')
        elif len(set(map(flat, t2))) < len(t2):
            out.append('terms: 1 term has 2 meanings')
    # decision packs
    if kind == 'decision' and not small:
        m = w.get('measure', {})
        for k in ('name', 'formula', 'today'):
            if weak(m.get(k), 2):
                out.append(f"measure: '{k}' is missing. Define the word the request is about, and state it")
        op = w.get('options', [])
        if len(op) < 3 or not any(o.get('nothing') for o in op):
            out.append('options: compare at least 3, and 1 of them is doing nothing')
        for c in w.get('conditions', []) or [{}]:
            if c.get('mark') not in ('shown', 'calculated', 'assumed'):
                out.append("conditions: list what must be true, each marked 'shown', 'calculated' or 'assumed'")
                break
        bq = w.get('board_questions', [])
        if len(bq) < 10 or any(not b.get('page') for b in bq):
            out.append(f'board_questions: {len(bq)} questions, {sum(not b.get("page") for b in bq)} without a page. Write 10, each with its page')
        for b in w.get('benefits', []) or [{}]:
            miss = [k for k in ('benefit', 'who', 'size', 'from', 'measured_by', 'owner') if weak(b.get(k))]
            if miss:
                out.append(f"benefits: '{b.get('benefit', '?')}' has no {', '.join(miss)}")
    if w.get('hours'):
        hr = w['hours']
        if abs(sum(u.get('hours', 0) for u in hr.get('uses', [])) - hr.get('total', 0)) > 0.01 * max(hr.get('total', 0), 1):
            out.append('hours: the uses do not add up to the total. Show the rest as "not yet assigned"')
        for u in hr.get('uses', []):
            if weak(u.get('use'), 3) or weak(u.get('owner'), 2):
                out.append('hours: a block has no use or no owner')
    if w.get('value_plan'):
        out += check_value_plan(w['value_plan'])
    if w.get('journey'):
        out += check_journey(w['journey'])
    if 'journey' in flat(card.get('request', '')) and 'customer' in flat(card.get('request', '')) and not w.get('journey'):
        out.append("journey: the request names a customer journey, and the data of the map is missing (journey.md)")
    # the action, the coverage and the thing that was named
    out += check_use(w.get('uses', []), w.get('sections', []), _use_pages(pages)) if small else \
        [f for f in check_use(w.get('uses', []), w.get('sections', []), _use_pages(pages)) if 'does not stand on slide' not in f]
    cov = w.get('coverage', [])
    if not small and len(cov) < 5:
        out.append(f'coverage: {len(cov)} questions. Take the list that fits (coverage.md, section 5), or write one')
    for c in cov:
        if not small and not c.get('page') and weak(c.get('why_not'), 8):
            out.append(f"coverage: '{c.get('q', '')[:50]}' has no page and no reason")
    order = [p for p in pages if p.get('kind') not in ('cover',)]
    asked = w.get('asked_for', [])
    if not asked:
        out.append('asked_for: list each thing the user named, in their words, with its page')
    for a in asked:
        if a.get('page') is None:
            out.append(f"asked_for: '{a.get('words')}' has no page")
    first = next((a for a in asked if a.get('exhibit')), None)
    if first and order:
        p = order[0]
        if first.get('page') != p['n'] or flat(first['words']) not in flat(p['topic']):
            out.append(f"asked_for: the user named the exhibit '{first['words']}'. It is slide 1, under that name")
    if not small:
        ex = [i for i, p in enumerate(order) if flat(p['topic']) == 'executive summary']
        if not ex or ex[0] > (1 if first else 0):
            out.append('pages: "Executive Summary" is slide 1, or slide 2 when the user named an exhibit')
    # pages
    seen = Counter(p.get('layout') for p in body)
    for lay, n in seen.items():
        if not lay:
            out.append(f'pages: {n} pages have no layout')
        elif n > 2 and not w.get('layout_reason'):
            out.append(f"pages: the layout '{lay}' is on {n} pages. At most 2")
    for i, p in enumerate(body):
        n = f"page {p['n']} {p['topic']}"
        if len({flat(x) for x in p.get('considered', [])}) < 3:
            out.append(f'{n}: name 3 charts of 3 families that were considered')
        if weak(p.get('reason'), 10):
            out.append(f'{n}: no reason for the chart')
        if weak(p.get('compares'), 8):
            out.append(f'{n}: finish the sentence "The reader compares ___ with ___"')
        if weak(p.get('sub'), 15):
            out.append(f'{n}: no conclusion')
        if weak(p.get('gallery'), 3):
            out.append(f'{n}: which gallery page was opened, and what was taken from it?')
        if not small and i < len(body) - 1 and weak(p.get('link'), 5):
            out.append(f'{n}: which question links it to the next page?')
        if not small and flat(p.get('link', '')).startswith('and also'):
            out.append(f'{n}: "and also" is no link')
    out += _breaks(w, pages, small)
    c = w.get('colours', {})
    if set(c) - set(ROLES) or 'subject' not in c or 'context' not in c:
        out.append("colours: give 1 hex for each role: 'subject' and 'context', and 'problem' where something is wrong")
    return out


def _breaks(w, pages, small):
    out, secs = [], w.get('sections', [])
    br = [p for p in pages if p.get('kind') == 'break']
    if w.get('investor_pack') or small:
        if br:
            out.append('section breaks: none in an investor pack or on 1 to 5 slides')
        return out
    n = len([p for p in pages if p.get('kind') not in ('break',)])
    if n >= 12 and len(secs) >= 3:
        at = {p['n']: p for p in pages}
        for s in secs:
            b = at.get(min(s['slides']) - 1)
            if not b or b.get('kind') != 'break' or flat(b.get('section', '')) != flat(s['name']):
                out.append(f"section '{s['name']}': no section break stands directly before slide {min(s['slides'])}")
            if len(s['slides']) < 2:
                out.append(f"section '{s['name']}': 1 slide only. Join it to its neighbour")
    elif br and n < 12:
        out.append('section breaks: only in a pack of 12 slides or more')
    if br and len(br) > len(pages) / 5:
        out.append(f'section breaks: {len(br)} of {len(pages)} slides. At most 1 in 5, so join sections')
    return out


# ---------------------------------------------------------------- the finished pack
def final_faults(w, out_dir):
    from pagecheck import variety, gridlines, line_charts, dark_share
    rd = lambda f, d: json.load(open(os.path.join(out_dir, f), encoding='utf-8')) if os.path.exists(os.path.join(out_dir, f)) else d
    out, text, ex, icons, checks = plan_faults(w), rd('text.json', {}), rd('exhibits.json', []), rd('icons.json', {}), rd('checks.json', {})
    pages, small = w.get('pages', []), is_small(w)
    names = {p['name']: p for p in pages}
    body = [p for p in pages if p.get('kind') not in FURNITURE]
    gone = [p['name'] for p in pages if not os.path.exists(os.path.join(out_dir, p['name'] + '.png'))]
    if gone:
        return list(dict.fromkeys(out)) + [f'{n}: planned and not rendered' for n in gone]
    for p in pages:
        for i in checks.get(p['name'], []):
            out.append(f"{p['name']}: {i}")
    if not small and (points(w) or 0) >= 4 and not first_cut_ok(w):
        out.append(FIRST_CUT)
    out += check_use(w.get('uses', []), w.get('sections', []), _use_pages(pages, lambda p: text.get(p['name'], ''))) if not small else []
    # facts
    real = lambda k: {f['id']: f for f in w.get(k, []) if not weak(f.get('text'))}          # the empty rows of the new file do not count
    F, E = real('facts'), real('estimates')
    for f in F.values():
        if weak(f.get('source'), 3) or not (f.get('link') or f.get('page') or f.get('given_by_user')):
            out.append(f"fact {f['id']}: no source with a page or a link")
    for f in E.values():
        if weak(f.get('basis'), 5):
            out.append(f"estimate {f['id']}: no basis")
    done = {}
    for e in ex:
        done.setdefault(e['page'], []).append(e)
        if e['page'] not in names:
            out.append(f"exhibit '{e['title']}' belongs to {e['page']}, which is not in the pack")
        if e.get('concept'):
            if 'illustrative' not in flat(e['title']):
                out.append(f"{e['page']}: the heading of a concept picture ends with 'Illustrative'")
            continue
        bad = [i for i in e.get('facts', []) if i not in F and i not in E]
        if not e.get('facts') or bad:
            out.append(f"{e['page']} '{e['title']}': no fact stands behind its marks" + (f' ({bad} not listed)' if bad else ''))
    for p in body:
        if p['name'] not in done:
            out.append(f"{p['name']}: no exhibit is recorded")
    out += line_charts(ex) + scale_faults(ex) + bridge_faults(ex) + stranger_faults(w, body, rd('large.json', {}), ex)
    # icons
    ok = {i['icon']: i for i in w.get('icons', [])}
    used = {i[0] for n in names for i in icons.get(n, [])}
    for i in sorted(used):
        if i not in ok:
            out.append(f"icon '{i}': not in 'icons'. Cover the label, name the object, and note whether they match")
        elif ok[i].get('match') is not True or weak(ok[i].get('object'), 2):
            out.append(f"icon '{i}': no match with '{ok[i].get('label')}'")
    # agreement, names, coverage
    out += check_quantities(w.get('quantities', [])) + check_sums(w.get('sums', [])) + check_events(w.get('events', []))
    secs = [flat(s['name']) for s in w.get('sections', [])]
    if not small:
        su = next((p for p in body if flat(p['topic']) == 'executive summary'), None)
        t = flat(text.get(su['name'], '')) if su else ''
        out += [f"Executive Summary: the part '{s}' is not on it" for s in secs if s not in t]
        for p in pages:
            if p.get('kind') == 'break':
                out += [f"{p['name']}: the break does not show the section '{s}'" for s in secs if s not in flat(text.get(p['name'], ''))]
    tops = rd('tops.json', {})
    for p in body:
        if sum(s in flat(tops.get(p['name'], '')) for s in secs) >= 2:
            out.append(f"{p['name']}: the sections are listed at the top of a content slide")
    for p in body:
        html = os.path.join(out_dir, p['name'] + '.html')
        if os.path.exists(html):
            out += [f"{p['name']}: {g}" for g in gridlines(open(html, encoding='utf-8').read())]
        if 'chain' in flat(p.get('family', '')) or 'process' in flat(p.get('family', '')):
            d = dark_share(os.path.join(out_dir, p['name'] + '.png'))
            if d > .10:
                out.append(f"{p['name']}: {d:.0%} of the page is dark or strong colour. At most 10% on a value chain or a process")
    out += variety(out_dir, [p['name'] for p in body], [p['name'] for p in pages if p.get('kind') == 'break'], ex)[0]
    for f in w.get('left_out', []):
        if weak(f.get('reason'), 8):
            out.append(f"left out without a reason: {f.get('fact')}")
        if f.get('measured_loss') and 'cause' in flat(f.get('reason', '')):
            out.append(f"left out: '{f.get('fact')}' is a measured loss. An unknown cause is no reason to hide it")
    if any(ch.isdigit() for n in names for ch in re.sub(r'\b(19|20)\d\d\b|\b\d\b', '', text.get(n, ''))) and not F and not E:
        out.append('facts: the pages hold figures, and no fact is listed')
    if weak(w.get('limits'), 10):
        out.append('limits: write 1 line on what the pack does not cover')
    return list(dict.fromkeys(out))


FIRST_CUT = ('first_cut: a pack with 4 points or more shows the outline and 1 finished slide first. Send them, wait, and note the '
             "answer in 'first_cut': 'go', 'changed', or 'told not to ask' with the user's words")


def first_cut_ok(w):
    c = w.get('first_cut', {})
    return c.get('answer') in ('go', 'changed', 'told not to ask') and not weak(c.get('words'), 2)


# ---------------------------------------------------------------- the empty file
def empty(n):
    page = lambda i: dict(n=i, name=f'p{i:02d}', topic='', kind='content', sub='<the conclusion>', serves='<a content of the card, or summary>',
                          link='<the question that leads to the next page>', layout='', family='', considered=['', '', ''], reason='',
                          compares='<the reader compares ___ with ___>', gallery='<page opened, and what was taken>')
    return dict(
        request_card=dict(request='<word for word>', words=[], role='', moment='', scene='set by the user | the present day', scene_date='', reader='',
                          decision='', product='', contents=[dict(name='', main=True)] + [dict(name='') for _ in range(5)], not_wanted='',
                          kind='document | mechanism | topic | broad | decision', sent_to_user=''),
        questions=[dict(asked='', proposed='', rules_out='', answer='', about_result=True)],
        asked_for=[dict(words='', page=None, exhibit=False)],
        difficulty=dict(no_source_holds_the_answer=None, cannot_be_seen_or_counted=None, reader_must_decide=None, several_interests=None,
                        only_the_user_knows=None, two_structures_make_sense=None),
        thinking=dict(believes_now='', can_say_after='', structures=[dict(parts=[], why_lost=''), dict(parts=[], why_lost='')], why_chosen='', outline_sent=''),
        paper=dict(believes_now='', answer='', would_change_the_answer='', status_today='', status_source='',
                   claims=[dict(claim='', meaning='', known='', cause='', compared='', price='', reaction='', next='', expert='',
                                proof='published | calculated | estimate | illustrative', basis='', amount=None, status='kept | cut')],
                   attack=dict(by='fresh reader | builder alone', why_alone='', objections=[dict(text='', result='claim cut | claim changed | number changed | page added | answered on page')])),
        uses=[dict(who='', action='<a verb>', answer='', needs='', first_said=[1, '<words on that slide>'], handed_over=[n, '<words on that slide>'])],
        sections=[dict(name='', question='', before='', after='', action='<same words as in uses>', slides=[])],
        measure=dict(name='', formula='', today=''), conditions=[dict(text='', mark='shown | calculated | assumed')],
        options=[dict(name='Do nothing', nothing=True)], benefits=[], hours=None, board_questions=[], value_plan=None, journey=None,
        coverage=[dict(q='', page=None, why_not='')], terms=[dict(term='', meaning='')],
        first_cut=dict(answer='go | changed | told not to ask', words=''), colours=dict(subject='#', context='#', problem='#'),
        pages=[page(i + 1) for i in range(n)],
        facts=[dict(id='F01', text='<exact wording>', source='', page='', link='', date='')], estimates=[dict(id='E01', text='', basis='')],
        stranger=[dict(page='', by='fresh reader | builder, notes closed', sentence='', same_message=None,
                       numbers=[dict(shown='', meaning='<what it counts, for whom>', unit='')], worked_out='<nothing, or what had to be worked out>')],
        left_out=[], quantities=[], sums=[], events=[], icons=[dict(icon='', label='', object='', match=None)], limits='')


def load(path='work.json'):
    return json.load(open(path, encoding='utf-8'))


def main(a):
    cmd, path = (a[0] if a else ''), 'work.json'
    if '--work' in a:
        path = a[a.index('--work') + 1]
    if cmd == 'new':
        if os.path.exists(path):
            raise SystemExit(f'{path} exists already. Nothing was changed')
        n = int(a[a.index('--slides') + 1]) if '--slides' in a else 1
        json.dump(empty(n), open(path, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
        print(f'{path} written, {n} slides. Fill request_card first, then run: preflight.py request')
        return
    if cmd not in ('request', 'journey', 'plan', 'final'):
        raise SystemExit(__doc__)
    w = load(path)
    f = {'request': lambda: check_request(w['request_card']), 'journey': lambda: check_journey(w['journey']), 'plan': lambda: plan_faults(w),
         'final': lambda: final_faults(w, a[a.index('--out') + 1] if '--out' in a else 'out')}[cmd]()
    print('\n'.join(f) if f else 'OK')
    print(f'{cmd}: {len(f)} faults')
    if f:
        raise SystemExit(1)


if __name__ == '__main__':
    main(sys.argv[1:])
