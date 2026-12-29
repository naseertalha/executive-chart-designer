"""Was the request understood? Run on the card alone before the first search (preflight.py request) and with the pages
before anything is drawn (preflight.py plan). It cannot read minds: the builder fills in the card, so 1 line of it goes
to the user, and the reader who attacks the thinking gets the request first."""
from vague import weak

SCENE = ('set by the user', 'the present day')
KINDS = ('document', 'mechanism', 'topic', 'broad', 'decision')


def check_request(card, pages=None):
    out, req = [], str(card.get('request', '')).casefold()
    for k in ('request', 'role', 'moment', 'reader', 'decision', 'product', 'sent_to_user'):
        if weak(card.get(k), 3):
            out.append(f"card: '{k}' is empty or vague")
    if card.get('kind') is not None and card['kind'] not in KINDS:
        out.append(f"card: 'kind' must be 1 of {', '.join(KINDS)}")
    if not card.get('words'):
        out.append('card: no words of the user are quoted')
    for w in card.get('words', []):
        if w.casefold() not in req:
            out.append(f"card: '{w}' does not stand in the request")
    if card.get('scene') not in SCENE:
        out.append("card: 'scene' must be 'set by the user' or 'the present day'")
    if card.get('scene') == 'set by the user' and not card.get('scene_date'):
        out.append("card: the user sets the scene, but 'scene_date' is empty")
    con = card.get('contents', [])
    if len(con) < 6:
        out.append(f'card: only {len(con)} contents, a professional expects at least 6')
    if not any(c.get('main') for c in con):
        out.append('card: no content is marked as the main one')
    if pages is None:
        return out
    small = len([p for p in pages if p.get('serves') != 'summary']) < 6
    names, count = [c['name'] for c in con], {}
    for p in pages:
        if p.get('kind') in ('cover', 'break', 'conclusion', 'notes'):
            continue
        s = p.get('serves')
        if s == 'summary':
            continue
        if s not in names:
            out.append(f"page {p['n']} {p['topic']}: answers nothing on the card")
        else:
            count[s] = count.get(s, 0) + 1
        if card.get('scene') == 'set by the user' and str(p.get('facts_to', '')) > str(card.get('scene_date', '9999')):
            out.append(f"page {p['n']} {p['topic']}: uses facts of {p['facts_to']}, after the date set by the user")
    for c in con:
        if small:                                  # 1 to 5 slides: contents share a slide, but the main one needs its own
            if c.get('main') and not count.get(c['name']):
                out.append(f"content '{c['name']}' is the main one and has no page")
            continue
        if not count.get(c['name']) and weak(c.get('why_no_page'), 12):
            out.append(f"content '{c['name']}' has no page")
        if c.get('main') and count and count.get(c['name'], 0) < max(count.values()):
            out.append(f"content '{c['name']}' is the main one but does not have the most pages")
    return out
