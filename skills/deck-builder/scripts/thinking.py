"""The gate before drawing. paper = the Thinking Paper as data. No page is drawn while faults remain.
It sees whether an answer is there and not whether it is true. That is the work of the attack."""
from vague import weak

QUESTIONS = ('meaning', 'known', 'cause', 'compared', 'price', 'reaction', 'next', 'expert')
REPORT = ('meaning', 'known', 'compared', 'next', 'expert')       # a plain report or an explanation of how something works
RESULTS = ('claim cut', 'claim changed', 'number changed', 'page added', 'answered on page')


def check_thinking(paper, small=False, kind='decision'):
    """small: 1 to 3 easy slides, 1 claim and 3 objections are enough. kind: the kind on the request card."""
    out, now = [], paper.get('scene') == 'the present day'
    for k in ('request', 'reader', 'he_believes', 'answer', 'would_change_the_answer') + (('status_today',) if now else ()):
        if weak(paper.get(k, paper.get('believes_now') if k == 'he_believes' else None), 3):
            out.append(f"paper: '{k if k != 'he_believes' else 'believes_now'}' is empty or vague")
    if now and str(paper.get('status_today', '')).strip() and weak(paper.get('status_source'), 5):
        out.append("paper: 'status_today' has no source and date")
    for k in ('role', 'moment', 'product'):
        if weak(paper.get(k), 3):
            out.append(f"request: '{k}' is empty")
    if paper.get('scene') not in ('set by the user', 'the present day'):
        out.append("request: 'scene' must be 'set by the user' or 'the present day'")
    if len(paper.get('usual_contents', [])) < 6:
        out.append('request: fewer than 6 contents that a professional expects in this product')
    claims = [c for c in paper.get('claims', []) if c.get('status') != 'cut']
    if len(claims) < (1 if small else 3):
        out.append(f'paper: {len(claims)} claims, at least {1 if small else 3} are needed')
    for c in claims:
        n = c['claim'][:60]
        for q in (REPORT if kind in ('document', 'mechanism') else QUESTIONS):
            if weak(c.get(q), 15):
                out.append(f"{n}: question '{q}' is not answered")
        if c.get('proof') not in ('published', 'calculated', 'estimate', 'illustrative'):
            out.append(f"{n}: published, calculated, estimate or illustrative?")
        if c.get('proof') == 'estimate' and weak(c.get('basis'), 5):
            out.append(f"{n}: an estimate without a basis")
    at, need = paper.get('attack', {}), 3 if small else 8
    if at.get('by') not in ('fresh reader', 'builder alone'):
        out.append("attack: 'by' must be 'fresh reader' or 'builder alone'")
    if at.get('by') == 'builder alone' and not str(at.get('why_alone', '')).strip():
        out.append("attack: builder alone needs 'why_alone', and the delivery must say so")
    ob = at.get('objections', [])
    if len(ob) < need:
        out.append(f'attack: only {len(ob)} objections, at least {need} are needed')
    for o in ob:
        if weak(o.get('text'), 12):
            out.append(f"attack: an objection is empty or vague: '{o.get('text', '')}'")
        if o.get('result') not in RESULTS:
            out.append(f"attack: '{o.get('text', '')[:50]}' has no result")
    if ob and not any(o.get('result') in RESULTS[:3] for o in ob):
        out.append('attack: nothing was cut or changed, so it was not a real attack')
    v = [abs(c['amount']) for c in claims if c.get('amount') and c.get('proof') == 'estimate']
    if len(v) >= 4 and max(v) < 2 * min(v):
        out.append(f'amounts: {len(v)} estimates lie between {min(v)} and {max(v)}. Real effects differ more, so check whether they were filled in to reach a total')
    if paper.get('drawn_before_attack'):
        out.append('order: a page was drawn before the attack')
    return out
